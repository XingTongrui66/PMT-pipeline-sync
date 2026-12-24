#!/usr/bin/env python3
"""Send email via Outlook/Office365 SMTP (smtp.office365.com:587, STARTTLS)."""

import argparse
import base64
import binascii
import mimetypes
import os
import re
import smtplib
import ssl
import sys
from email import encoders as _enc
from email.header import Header, decode_header as _decode_header
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr, formatdate, getaddresses, make_msgid
from pathlib import Path

SMTP_HOST = "smtp.office365.com"
SMTP_PORT = 587
_SKILL_ROOT = Path(__file__).resolve().parent.parent


def _sanitize_header(value):
    """Strip CR/LF to prevent header injection."""
    return re.sub(r"[\r\n]+", " ", value).strip()


def _decode_header_str(value):
    """Decode a possibly-encoded email header value to a plain string."""
    if value is None:
        return ""
    parts = []
    for raw, charset in _decode_header(str(value)):
        if isinstance(raw, bytes):
            parts.append(raw.decode(charset or "utf-8", errors="replace"))
        else:
            parts.append(raw)
    return "".join(parts)


def _load_dotenv():
    """Parse .env file without external dependencies."""
    env_path = _SKILL_ROOT / ".env"
    if not env_path.exists():
        return
    with env_path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip()
            # Strip a single matched outer quote pair only (e.g. "val" or 'val')
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
                value = value[1:-1]
            if key and key not in os.environ:
                os.environ[key] = value


def list_accounts():
    """Return list of (name, username) tuples for all configured accounts."""
    _load_dotenv()
    accounts = []
    default_user = os.environ.get("SMTP_USERNAME", "").strip()
    if default_user:
        accounts.append(("default", default_user))
    for key in sorted(os.environ):
        if key.startswith("SMTP_ACCOUNT_") and key.endswith("_USERNAME"):
            name = key[len("SMTP_ACCOUNT_"):-len("_USERNAME")].lower()
            address = os.environ[key].strip()
            if name and address:
                accounts.append((name, address))
    return accounts


def get_config(account=None):
    """Load and validate SMTP config for the given account name.

    account: None or 'default' uses SMTP_USERNAME/SMTP_PASSWORD.
    Other values load SMTP_ACCOUNT_<UPPER>_USERNAME / _PASSWORD.
    """
    _load_dotenv()
    if not account or account.lower() == "default":
        prefix = ""
        username = os.environ.get("SMTP_USERNAME", "").strip()
        password = os.environ.get("SMTP_PASSWORD", "").strip()
        from_addr = os.environ.get("SMTP_FROM", username).strip()
        from_name = os.environ.get("SMTP_FROM_NAME", "").strip()
    else:
        prefix = "SMTP_ACCOUNT_" + account.upper() + "_"
        username = os.environ.get(prefix + "USERNAME", "").strip()
        password = os.environ.get(prefix + "PASSWORD", "").strip()
        from_addr = os.environ.get(prefix + "FROM", username).strip()
        from_name = os.environ.get(prefix + "FROM_NAME", "").strip()

    if not username or not password:
        if not account or account.lower() == "default":
            print("Missing .env keys: SMTP_USERNAME / SMTP_PASSWORD")
        else:
            print("Missing .env keys: " + prefix + "USERNAME / " + prefix + "PASSWORD")
        print("Add to: " + str(_SKILL_ROOT / ".env"))
        sys.exit(1)

    if from_name:
        try:
            from_name.encode("ascii")
            display_from = formataddr((_sanitize_header(from_name), from_addr))
        except UnicodeEncodeError:
            display_from = Header(_sanitize_header(from_name), "utf-8").encode() + " <" + from_addr + ">"
    else:
        display_from = from_addr
    return username, password, from_addr, display_from


def _md_to_html(text):
    """Convert Markdown to HTML. Auto-installs markdown package if missing."""
    try:
        import markdown  # type: ignore
    except ImportError:
        import subprocess
        print("  Installing markdown package...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages", "markdown"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        import markdown  # type: ignore
    return markdown.markdown(text, extensions=["fenced_code", "tables"])


def _embed_images(html, base_dir):
    """Replace local or base64 <img src> values with cid: references.

    Returns (new_html, [(cid, bytes, subtype)]). Remote URLs and existing CID
    references are left untouched. Handles both quoted and unquoted src values.
    """
    attachments = []
    counter = [0]
    base_path = Path(base_dir) if base_dir else Path.cwd()

    # Only match src inside <img ...> tags; handles quoted and unquoted values
    img_src_re = re.compile(
        r'(<img\b[^>]*?\bsrc=)(["\']?)([^"\'\>\s]*)(\2)',
        re.IGNORECASE | re.DOTALL,
    )

    def add_image(data, subtype):
        counter[0] += 1
        cid = "img{:03d}@email".format(counter[0])
        attachments.append((cid, data, subtype))
        return cid

    def replace_src(match):
        prefix, quote, src, end_quote = match.group(1), match.group(2), match.group(3), match.group(4)
        src_lower = src.lower()
        if not src or src_lower.startswith(("http://", "https://", "cid:", "//")):
            return match.group(0)

        if src_lower.startswith("data:"):
            header, separator, encoded = src.partition(",")
            media_type = header[5:].split(";", 1)[0].lower()
            if not separator or not media_type.startswith("image/") or ";base64" not in header.lower():
                return match.group(0)
            try:
                data = base64.b64decode(re.sub(r"\s+", "", encoded), validate=True)
            except (binascii.Error, ValueError):
                return match.group(0)
            if not data:
                return match.group(0)
            cid = add_image(data, media_type.split("/", 1)[1])
            q = quote or '"'
            return "{}{}cid:{}{}".format(prefix, q, cid, q)

        if Path(src).is_absolute():
            candidate = Path(src).resolve()
        else:
            # Prevent path traversal: resolve and verify candidate stays under base_path
            candidate = (base_path / src).resolve()
            try:
                candidate.relative_to(base_path.resolve())
            except ValueError:
                return match.group(0)
        if not candidate.is_file():
            return match.group(0)
        mime_type, _ = mimetypes.guess_type(str(candidate))
        if not mime_type or not mime_type.startswith("image/"):
            return match.group(0)
        try:
            with candidate.open("rb") as fh:
                data = fh.read()
        except OSError:
            return match.group(0)
        if not data:
            return match.group(0)
        cid = add_image(data, mime_type.split("/", 1)[1])
        q = quote or '"'
        return "{}{}cid:{}{}".format(prefix, q, cid, q)

    new_html = img_src_re.sub(replace_src, html)
    return new_html, attachments


def _attach_html_body(msg, html, base_dir):
    """Attach HTML body with CID-embedded local or base64 images.

    Uses multipart/related with required RFC 2387 type param when images exist.
    """
    new_html, images = _embed_images(html, base_dir)
    if images:
        related = MIMEMultipart("related", type="text/html")
        related.attach(MIMEText(new_html, "html", "utf-8"))
        for cid, data, subtype in images:
            img_part = MIMEImage(data, _subtype=subtype)
            img_part.add_header("Content-ID", "<{}>".format(cid))
            img_part.add_header("Content-Disposition", "inline")
            related.attach(img_part)
            print("  Embedded image: " + cid)
        msg.attach(related)
    else:
        msg.attach(MIMEText(new_html, "html", "utf-8"))


def build_message_from_eml(args, display_from):
    """Load a complete .eml (RFC 822 MIME) file and prepare it for delivery.

    The .eml body, attachments, and inline images are preserved. From is forced
    to the authenticated account. Any Bcc header in the source is removed: Bcc
    recipients must be explicitly supplied through --bcc so they are never
    exposed in the delivered message.
    """
    import email as _email

    eml_path = Path(args.eml)
    if not eml_path.is_file():
        print("Error: eml file not found: " + args.eml)
        sys.exit(1)
    try:
        with eml_path.open("rb") as fh:
            msg = _email.message_from_binary_file(fh)
    except OSError as e:
        print("Error reading eml file: " + str(e))
        sys.exit(1)

    # Bcc must never be sent as a header or silently inherited from a source .eml.
    del msg["Bcc"]

    # Force From to the authenticated sender (anti-spoofing; Office365 requirement)
    del msg["From"]
    msg["From"] = display_from

    # CLI values override the .eml's own headers when provided
    if args.to:
        del msg["To"]
        msg["To"] = _sanitize_header(args.to)
    if args.subject:
        del msg["Subject"]
        msg["Subject"] = _sanitize_header(args.subject)
    if args.cc:
        del msg["Cc"]
        msg["Cc"] = _sanitize_header(args.cc)

    if not msg["To"] and not (args.bcc or "").strip():
        print("Error: no recipient — the .eml has no To header; pass --to")
        sys.exit(1)

    # Ensure required trace headers exist
    if not msg["Date"]:
        msg["Date"] = formatdate(localtime=True)
    if not msg["Message-ID"]:
        msg["Message-ID"] = make_msgid()

    return msg


def extract_addresses(addr_str):
    """Parse RFC2822 address string into a list of bare email addresses."""
    if not addr_str or not addr_str.strip():
        return []
    return [addr for _, addr in getaddresses([addr_str]) if addr]


def _validate_image_paths(image_paths):
    """Exit unless every requested image path exists and is an image file."""
    invalid = []
    for image_path in image_paths:
        path = Path(image_path)
        mime_type, _ = mimetypes.guess_type(str(path))
        if not path.is_file() or not mime_type or not mime_type.startswith("image/"):
            invalid.append(image_path)
    if invalid:
        print("Error: image file not found or is not a supported image: " + ", ".join(invalid))
        sys.exit(1)


def _validate_attachment_paths(attachment_paths):
    """Exit unless every requested attachment path exists and is a regular file."""
    missing = [attachment_path for attachment_path in attachment_paths if not Path(attachment_path).is_file()]
    if missing:
        print("Error: attachment file not found: " + ", ".join(missing))
        sys.exit(1)


def build_message(args, display_from):
    """Build MIMEMultipart message from parsed CLI args."""
    msg = MIMEMultipart("mixed")
    msg["From"] = display_from
    msg["To"] = _sanitize_header(args.to)
    msg["Subject"] = _sanitize_header(args.subject)
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid()
    if args.cc:
        msg["Cc"] = _sanitize_header(args.cc)

    # Build body
    if args.images:
        _validate_image_paths(args.images)
        image_width = getattr(args, "image_width", None)
        if image_width:
            img_style = "width:{};max-width:100%;display:block;margin:0 auto 16px".format(image_width)
        else:
            img_style = "max-width:100%;display:block;margin-bottom:16px"
        html = "".join('<img src="{}" style="{}">'.format(path, img_style) for path in args.images)
        _attach_html_body(msg, html, str(Path.cwd()))
    elif args.body_file:
        file_path = Path(args.body_file)
        if not file_path.is_file():
            print("Error: body file not found: " + args.body_file)
            sys.exit(1)
        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            print("Error: body file is not valid UTF-8: " + args.body_file)
            sys.exit(1)
        except OSError as e:
            print("Error reading body file: " + str(e))
            sys.exit(1)
        suffix = file_path.suffix.lower()
        base_dir = str(file_path.parent.resolve())
        if suffix in (".md", ".markdown"):
            _attach_html_body(msg, _md_to_html(content), base_dir)
        elif suffix in (".html", ".htm"):
            _attach_html_body(msg, content, base_dir)
        else:
            msg.attach(MIMEText(content, "plain", "utf-8"))
    elif args.body is not None:
        if not args.body.strip():
            print("Error: --body is empty")
            sys.exit(1)
        stripped = args.body.lstrip()
        if stripped.lower().startswith(("<!doctype", "<html")):
            _attach_html_body(msg, args.body, str(Path.cwd()))
        else:
            # Only convert to HTML if input contains unambiguous Markdown syntax markers
            if re.search(r"(^#{1,6}\s|^\s*[-*+]\s|\*\*[^*]|\*[^*].*\*|`[^`]|^\s{4}\S|\[.+?\]\()", args.body, re.MULTILINE):
                _attach_html_body(msg, _md_to_html(args.body), str(Path.cwd()))
            else:
                msg.attach(MIMEText(args.body, "plain", "utf-8"))
    else:
        print("Error: provide --body or --body-file")
        sys.exit(1)

    # File attachments: all paths have already been validated so the email is
    # never sent partially when a user-requested attachment is missing.
    attachment_paths = args.attach or []
    _validate_attachment_paths(attachment_paths)
    for attach_path in attachment_paths:
        p = Path(attach_path)
        mime_type, _ = mimetypes.guess_type(str(p))
        if mime_type and "/" in mime_type:
            maintype, subtype = mime_type.split("/", 1)
        else:
            maintype, subtype = "application", "octet-stream"
        try:
            with p.open("rb") as fh:
                data = fh.read()
        except OSError as e:
            print("Error: cannot read attachment: " + str(e))
            sys.exit(1)
        part = MIMEBase(maintype, subtype)
        part.set_payload(data)
        _enc.encode_base64(part)
        part.add_header("Content-Disposition", "attachment", filename=p.name)
        msg.attach(part)

    return msg


def send_message(msg, username, password, from_addr, bcc_str):
    """Send via Office365 SMTP using send_message() for correct line folding."""
    to_addrs = extract_addresses(msg.get("To", ""))
    cc_addrs = extract_addresses(msg.get("Cc", ""))
    bcc_addrs = extract_addresses(bcc_str) if bcc_str else []
    all_recipients = to_addrs + cc_addrs + bcc_addrs
    if not all_recipients:
        print("Error: no valid recipients in --to/--cc/--bcc")
        sys.exit(1)

    print("  Connecting to " + SMTP_HOST + ":" + str(SMTP_PORT) + " ...")
    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as server:
            server.ehlo()
            server.starttls(context=ssl.create_default_context())
            server.ehlo()
            server.login(username, password)
            server.send_message(msg, from_addr=from_addr, to_addrs=all_recipients)
    except smtplib.SMTPAuthenticationError:
        print("Error: authentication failed — check SMTP_USERNAME and SMTP_PASSWORD in .env")
        sys.exit(1)
    except (OSError, smtplib.SMTPException) as e:
        print("Error: " + str(e))
        sys.exit(1)


def check_login(account=None):
    """Verify SMTP credentials by logging in without sending anything.

    Exit 0 = credentials work; exit 1 = auth/connection failed.
    """
    username, password, _from_addr, _display_from = get_config(account)
    print("  Checking login for " + username + " at " + SMTP_HOST + ":" + str(SMTP_PORT) + " ...")
    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as server:
            server.ehlo()
            server.starttls(context=ssl.create_default_context())
            server.ehlo()
            server.login(username, password)
    except smtplib.SMTPAuthenticationError:
        print("CHECK FAILED: authentication rejected — the password was not accepted.")
        sys.exit(1)
    except (OSError, smtplib.SMTPException) as e:
        print("CHECK FAILED: could not connect/authenticate — " + str(e))
        sys.exit(1)
    print("CHECK OK: login succeeded, account is ready to send.")


def main():
    parser = argparse.ArgumentParser(description="Send email via Outlook/Office365 SMTP")
    parser.add_argument("--check", action="store_true", help="Only verify SMTP login works, then exit (no email sent)")
    parser.add_argument("--to", help="Recipient(s), comma-separated")
    parser.add_argument("--subject", help="Email subject")
    parser.add_argument("--body", default=None, help="Inline body: plain text, Markdown, or HTML")
    parser.add_argument(
        "--body-file",
        dest="body_file",
        default=None,
        help="Body file (.md/.markdown/.html/.htm or plain text)",
    )
    parser.add_argument(
        "--eml",
        default=None,
        help="Send a complete .eml (RFC 822 MIME) file as-is. From is forced to the "
             "authenticated account; --to/--subject/--cc override the .eml's headers if given",
    )
    parser.add_argument("--cc", default=None, help="CC recipient(s), comma-separated")
    parser.add_argument("--bcc", default=None, help="BCC recipient(s), comma-separated")
    parser.add_argument("--attach", nargs="+", default=[], help="File attachment paths")
    parser.add_argument("--images", nargs="+", default=[], help="Image paths to embed in email body")
    parser.add_argument("--image-width", dest="image_width", default="600px", help="Image display width, e.g. '600px' (default) or '100%%' for full width")
    parser.add_argument("--account", default=None, help="Account name to use (as configured in .env). Omit to use the default account. Use --list-accounts to see available accounts.")
    parser.add_argument("--list-accounts", dest="list_accounts", action="store_true", help="List all configured account names and exit")
    args = parser.parse_args()

    if args.list_accounts:
        accounts = list_accounts()
        if not accounts:
            print("No accounts configured in .env")
        else:
            for name, address in accounts:
                print(name + ": " + address)
        return

    if args.check:
        check_login(args.account)
        return

    # --eml is a self-contained email; --to/--subject are optional (taken from the file)
    if not args.eml and (not args.to or not args.subject):
        parser.error("the following arguments are required: --to, --subject")

    if args.eml and (args.body is not None or args.body_file is not None or args.images or args.attach):
        print("Error: use --eml alone, not with --body/--body-file/--images/--attach")
        sys.exit(1)
    if args.body is not None and args.body_file is not None:
        print("Error: use --body or --body-file, not both")
        sys.exit(1)
    if args.images and (args.body is not None or args.body_file is not None):
        print("Error: use --images alone, not with --body or --body-file")
        sys.exit(1)

    username, password, from_addr, display_from = get_config(args.account)

    print("[Send Email]")
    if args.eml:
        print("  EML file: " + args.eml)
    if args.to:
        print("  To: " + args.to)
    if args.cc:
        print("  Cc: " + args.cc)
    if args.bcc:
        print("  Bcc: " + args.bcc)
    if args.subject:
        print("  Subject: " + args.subject)
    if args.body_file:
        print("  Body file: " + args.body_file)
    if args.images:
        print("  Images: " + ", ".join(args.images))
    if args.attach:
        print("  Attachments: " + ", ".join(args.attach))

    if args.eml:
        msg = build_message_from_eml(args, display_from)
    else:
        msg = build_message(args, display_from)
    send_message(msg, username, password, from_addr, args.bcc)

    print("\nSent successfully")
    print("  To: " + (msg.get("To") or "(from .eml)" if args.eml else args.to))
    if msg.get("Cc"):
        print("  Cc: " + _decode_header_str(msg.get("Cc")))
    if args.bcc:
        print("  Bcc: (hidden)")
    print("  Subject: " + (_decode_header_str(msg.get("Subject")) or "(none)"))


if __name__ == "__main__":
    main()
