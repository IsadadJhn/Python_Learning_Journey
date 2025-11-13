            
def hubungan(status): #parameter = varaiebl sementara 
    match status:
        case 1:
            return "cuma temen"
        case 2:
            return "temen sonoan dikit"
        case 3:
            return "temen tapi saling pap"
        case 4:
            return "temen tapi jalan bareng "
        case 5:
            return "temen tapi mesra "
        case _:
            return "cuman kenal aja"
        
relasi = int(input("Masukkan status hubungan (1-5) :"))

print(hubungan(relasi))