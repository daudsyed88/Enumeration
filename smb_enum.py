# modules/smb_enum.py
from impacket.smbconnection import SMBConnection
from utils.logger import get_logger

logger = get_logger("SMB-Enum")

def enumerate_smb(target):
    results = {
        "target": target,
        "os_info": {},
        "shares": [],
        "status": "Not Found"
    }

    try:
        logger.info(f"Attempting anonymous SMB connection to {target}...")
        conn = SMBConnection(target, target, sess_port=445, timeout=5)
        
        conn.login('', '')
        results["status"] = "Success"
        logger.warning(f"Anonymous login successful on {target}!")

        # Get OS Fingerprint
        try:
            os_name = conn.getServerOS()
            results["os_info"] = {"os": os_name, "domain": conn.getServerDomain()}
            logger.info(f"OS Identified: {os_name}")
        except:
            logger.info("Could not determine exact OS version.")

        # Fetch share list
        logger.info("Fetching share list...")
        try:
            shares = conn.listShares()
            for share in shares:
                # ACCESSING ATTRIBUTES DIRECTLY:
                # Impacket objects use 'shi1_netname' for the share name
                raw_name = share['shi1_netname']
                # Clean up the string (remove null bytes and whitespace)
                share_name = raw_name.replace('\x00', '').strip()
                
                results["shares"].append(share_name)
                logger.warning(f"Share Found: {share_name}")
        except Exception as share_error:
            logger.error(f"Could not list shares: {share_error}")

        conn.logoff()

    except Exception as e:
        logger.error(f"SMB Error on {target}: {e}")
        results["status"] = f"Error: {str(e)}"

    return results
