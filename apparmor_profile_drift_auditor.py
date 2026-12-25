import os,json
print(json.dumps(dict(tool='AppArmor_Profile_Drift_Auditor',load=os.getloadavg())))
