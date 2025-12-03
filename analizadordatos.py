import json
import yaml

with open("datos.json", "r", encoding="utf-8") as f:
    datos = json.load(f)

print("Campos leídos desde datos.json:")
for k, v in datos.items():
    print(f"  {k}: {v}")

print("\nRepresentación YAML:")
print(yaml.dump(datos, sort_keys=False, allow_unicode=True))
