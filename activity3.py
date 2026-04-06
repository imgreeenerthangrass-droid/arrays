setx = {"green", "blue"}
sety = {"blue", "yellow"}
print("Original set elements: ")
print(setx)
print(sety)
print("\nOperations: ")
setz = setx.intersection(sety)
seta = setx.union(sety)
setb = setx.difference(sety)
print("Intersection:", setz)
print("Union: ", seta)
print("Difference: ", setb)