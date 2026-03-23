#int Contar Tubulares
#float Medir profundidades con decimales
#str Etiquetar 
#bool Interruptores True/False


#PH (psi)= TVD (ft)*Densidad (ppg)*0.052
Profundidad= 8500 #ft
Densidad= 10.5 #ppg
Factor_de_conversion = 0.052
PH= Profundidad*Densidad*Factor_de_conversion
print("La Presion Hidrostatica es:", PH, "psi")
