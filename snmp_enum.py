# modules/snmp_enum.py
from pysnmp.hlapi import SnmpEngine, CommunityData, UdpTransportTarget, \
                         ContextData, ObjectType, ObjectIdentity, getCmd
from utils.logger import get_logger

logger = get_logger("SNMP-Enum")

def enumerate_snmp(target, community='public', port=161):
    results = {
        "target": target, 
        "community": community, 
        "sysDescr": None, 
        "status": "No Response"
    }
    
    logger.info(f"Attempting SNMP walk on {target} with community '{community}'...")
    
    try:
        # Direct synchronous call to the generator
        iterator = getCmd(
            SnmpEngine(),
            CommunityData(community, mpModel=1),
            UdpTransportTarget((target, port), timeout=2, retries=0),
            ContextData(),
            ObjectType(ObjectIdentity('1.3.6.1.2.1.1.1.0'))
        )

        # We pull the first result out of the generator
        errorIndication, errorStatus, errorIndex, varBinds = next(iterator)

        if errorIndication:
            logger.warning(f"SNMP result: {errorIndication}")
            results["status"] = str(errorIndication)
        elif errorStatus:
            logger.error(f"SNMP Status Error: {errorStatus.prettyPrint()}")
            results["status"] = "Protocol Error"
        else:
            for varBind in varBinds:
                results["sysDescr"] = varBind[1].prettyPrint()
                results["status"] = "Success"
                logger.warning(f"SNMP Data Retrieved: {results['sysDescr'][:50]}...")

    except Exception as e:
        logger.error(f"SNMP Module Error: {e}")
        results["status"] = "Internal Error"

    return results
