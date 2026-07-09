from models.adif_record import AdifRecord

record = AdifRecord()

record["CALL"] = "UR9QQ"

record["MODE"] = "CW"

record["DXCC"] = "288"

print(record.call)

print(record.mode)

print(record.dxcc)

print(record.to_adif())
