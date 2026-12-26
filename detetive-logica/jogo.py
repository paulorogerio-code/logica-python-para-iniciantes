suspeitos={'Ana':False,'Bruno':True,'Carla':False}
print([n for n,culpado in suspeitos.items() if culpado])
