# modules/smtp_enum.py
import socket
from utils.logger import get_logger

logger = get_logger("SMTP-Enum")

def enumerate_smtp(target, usernames=['root', 'admin', 'user', 'test'], port=25):
    results = {
        "target": target,
        "found_users": [],
        "vrfy_supported": False,
        "status": "No Response"
    }

    try:
        logger.info(f"Connecting to SMTP on {target}:{port}...")
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((target, port))
        
        # Receive the initial banner (e.g., 220 mail.example.com ESMTP)
        banner = s.recv(1024).decode(errors='ignore')
        results["status"] = "Connected"
        logger.info(f"SMTP Banner: {banner.strip()}")

        for user in usernames:
            # Send the VRFY command
            s.send(f"VRFY {user}\r\n".encode())
            response = s.recv(1024).decode(errors='ignore')
            
            # Response code 250/252 indicates user exists or is accepted
            if "250" in response or "252" in response:
                results["found_users"].append(user)
                results["vrfy_supported"] = True
                logger.warning(f"Possible user found: {user}")
            
        s.close()
    except Exception as e:
        if "timed out" in str(e).lower():
            logger.warning(f"SMTP connection timed out on {target}")
        else:
            logger.error(f"SMTP error on {target}: {e}")

    return results
