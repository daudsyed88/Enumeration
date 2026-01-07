# modules/netbios_enum.py
from impacket.nmb import NetBIOS
from utils.logger import get_logger

logger = get_logger("NetBIOS-Enum")

def enumerate_netbios(target):
    results = {
        "target": target,
        "name": None,
        "status": "Not Found"
    }

    try:
        logger.info(f"Querying NetBIOS name for {target}...")
        nb = NetBIOS()
        
        # In newer Impacket versions, we use getnamebyip
        # It returns a list of names for the given IP
        names = nb.getnamebyip(target, timeout=3)
        
        if names:
            # We take the first name from the list
            results["name"] = names[0].get_name()
            results["status"] = "Success"
            logger.warning(f"NetBIOS Name Resolved: {results['name']}")
        
    except Exception as e:
        if "timed out" in str(e).lower():
            logger.warning(f"NetBIOS query timed out on {target}")
        else:
            # If the service isn't there, it often returns an empty list or specific error
            logger.info(f"No NetBIOS response from {target} (Service likely closed)")

    return results
