from models.adif_field import AdifField

field = AdifField("CALL", "UR9QQ")

print(field)

print(field.length)

print(field.to_adif())
