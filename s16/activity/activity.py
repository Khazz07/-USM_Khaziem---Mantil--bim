import ifcopenshell

# 3. Load the IFC file and print its schema (IFC version)
ifc_file = ifcopenshell.open("AC20-FZK-Haus.ifc")
print("IFC Schema Version:", ifc_file.schema)
print("-" * 40)

# 4. Find all IfcStair elements and print the names and IDs
stairs = ifc_file.by_type("IfcStair")
print(f"Found {len(stairs)} IfcStair element(s):")
for stair in stairs:
    print(f"  ID: {stair.GlobalId} | Name: {stair.Name}")
print("-" * 40)

# 5. Find all IfcSlab elements and print the names and IDs
slabs = ifc_file.by_type("IfcSlab")
print(f"Found {len(slabs)} IfcSlab element(s):")
for slab in slabs:
    print(f"  ID: {slab.GlobalId} | Name: {slab.Name}")
print("-" * 40)

# 6. Rename all slabs (Renamed_Slab_1, Renamed_Slab_2, etc.)
print("Renaming slabs...")
for i, slab in enumerate(slabs, 1):
    slab.Name = f"Renamed_Slab_{i}"
    print(f"  Updated ID: {slab.GlobalId} -> New Name: {slab.Name}")
print("-" * 40)

# 7. Print the building storeys (name and elevation)
storeys = ifc_file.by_type("IfcBuildingStorey")
print("Building Storeys:")
for storey in storeys:
    print(f"  Storey: {storey.Name} | Elevation: {storey.Elevation}")
print("-" * 40)

# 8. List all unique object types in the file using a loop
unique_types = set()
for element in ifc_file:
    unique_types.add(element.is_a())

print("Unique Object Types in File:")
for obj_type in sorted(unique_types):
    print(f"  - {obj_type}")
print("-" * 40)

# 9. Get and print the project name (Stretch Goal)
project = ifc_file.by_type("IfcProject")[0]
print("Project Name:", project.Name)
print("-" * 40)

# 10. Save your updated IFC file
output_filename = "AC20-FZK-Haus_renamed.ifc"
ifc_file.write(output_filename)
print(f"Successfully saved updated IFC file as '{output_filename}'")