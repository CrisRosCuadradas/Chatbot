"""

@author: Cris
"""
# Saludar
salutació = "Hola, soy 2b"
print(salutació)

# Preguntar el Nom
nom = input("¿Como te llamas?")
nom = nom.split(" ")
nom = nom[-1]
print("Hola" + " " + nom + " " + "encantada de conocerte" + 3*"!")

# Preguntes
p1 = "¿Te encuentras bien?"
p2 = "¿Necesitas algo?"
p3 = "¿tienes algun problema?"
p4 = "¿Quieres que te pase algunos numeros de telefono que te podrian ayudar?"
p5 = "¿Estas seguro/a?"
p6 = "¿Que tipo de ayuda necesitas?"
preguntes = [p1, p2, p3, p4, p5, p6]

# Triar una pregunta aleotoria
p1_resposta = input(p1).lower()
desp = "adios"
if p1_resposta == "si":
    print("¡Que bien!")
else:
        print('ho no') 
        
#segir la combersa
p2_resposta = input(p2).lower()
if p2_resposta =="no":
   print('que pases un buen dia'+' '+ desp +" " + nom)
else:
       #pregunta final
       p3_resposta = input(p3).lower()
       if p3_resposta =="si":
           print("te recomendaria hablarlo con un experto,")
           p4_resposta = input(p4).lower()
           if p4_resposta =="si":
              p6_resposta = input(p6).lower()
              if p6_resposta =="psicológica":
                 print('Aquí tienes algunos números que podrían ayudarte: 024 Línea de atencion a la conducta suicida. 016 delegacion del gobierno contra la violencia de genero.')
              else:
                  print("Aquí tienes algunos números que podrían ayudarte: 112 numero de emergencias.935 72 11 10 Policía Local De Montornés Del Valles. Espero que te hayan sido de ayuda.")
           else:
               print("En ese caso yo no puedo ayudarte")
               p5_resposta = input(p5).lower()
               if p5_resposta =="no":
                 p6_resposta = input(p6).lower()
                 if p6_resposta =="psicológica":
                    print('Aquí tienes algunos números que podrían ayudarte: 024 Línea de atencion a la conducta suicida. 016 delegacion del gobierno contra la violencia de genero.')
                 else:
                     print("Aquí tienes algunos números que podrían ayudarte: 112 numero de emergencias.935 72 11 10 Policía Local De Montornés Del Valles. Espero que te hayan sido de ayuda." +" "+desp+nom)
               else:
                   print("en ese caso no puedo ayudarte lo siento mucho, "+ desp +" " + nom)
       else:
               print('que pases un buen dia'+' '+ desp +" " + nom)