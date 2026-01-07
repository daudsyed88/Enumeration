# modules/ldap_enum.py
from ldap3 import Server, Connection, ALL, SAFE_SYNC
from utils.logger import get_logger

logger = get_logger("LDAP-Enum")

def enumerate_ldap(target, timeout=5):
    results = {
        "target": target,
        "naming_contexts": [],
        "domain_functionality": None,
        "anonymous_bind": False
    }

    try:
        logger.info(f"Attempting anonymous LDAP bind to {target}...")
        server = Server(target, get_info=ALL, connect_timeout=timeout)
        
        # Attempting anonymous bind
        with Connection(server, auto_bind=True) as conn:
            results["anonymous_bind"] = True
            logger.warning(f"Anonymous LDAP bind successful on {target}!")

            # Get naming contexts (useful for further querying)
            if server.info.naming_contexts:
                results["naming_contexts"] = server.info.naming_contexts
                logger.info(f"Found naming contexts: {results['naming_contexts']}")
            
            # Identify Domain Controller info
            results["domain_functionality"] = getattr(server.info, 'domain_functionality', 'Unknown')

    except Exception as e:
        if "logon failure" in str(e).lower() or "anonymous" in str(e).lower():
            logger.warning(f"LDAP on {target}: Anonymous bind restricted.")
        else:
            logger.error(f"LDAP Error on {target}: {e}")

    return results
