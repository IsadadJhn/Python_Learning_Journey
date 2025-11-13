a = 12
b = 5
c = 4
#operasi pertambahan
hasil=a+b
print(a,'+',b,"=", hasil)
#operasi pengurangan
hasil=a-b
print(a,'-',b,"=", hasil)
#operasi perkalian
hasil=a*b
print(a,'*',b,"=", hasil)
#operasi pembagian
hasil=a/b
print(a,'/',b,"=", hasil)
#operasi floor division
hasil=a//b
print(a,'//',b,"=", hasil)
#operasi modulus
hasil=a%b
print(a,'%',b,"=", hasil)

#prioritas operasi /operator precedence
"""
    1.()
    2.eksponen/pangkat **
    3.perkalian dan kawan-kawannya * / % //
    4.pertambahan dan pengurangan
"""
hasil = a ** (b + c) * a /c - b % c // b
print(a,"**","(",b,"+",c,")" ,"*",a ,"/",c,"-",b,"%",c,"//",b, "=",hasil )