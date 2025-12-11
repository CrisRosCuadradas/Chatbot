# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 09:34:05 2025

@author: Cris
"""

def saludar():
    salutacio = "Hola, soy 2b"
    print(salutacio)

def pedir_nombre():
    nom = input("¿Cómo te llamas? ").strip()
    nom = nom.split(" ")[-1]
    print("Hola " + nom + " encantada de conocerte" + "!!!")
    return nom

def preguntar_bienestar():
    p1 = "¿Te encuentras bien? "
    respuesta = input(p1).lower()
    if respuesta == "si":
        print("¡Qué bien!")
        return True
    else:
        print("ho no")
        return False

def preguntar_necesitas_algo(nom):
    p2 = "¿Necesitas algo? "
    respuesta = input(p2).lower()
    if respuesta == "no":
        print("que pases un buen dia adios " + nom)
        return False
    return True

def preguntar_problema():
    p3 = "¿tienes algun problema? "
    respuesta = input(p3).lower()
    return respuesta == "si"

def ofrecer_ayuda():
    p4 = "¿Quieres que te pase algunos números de teléfono que te podrían ayudar? "
    respuesta = input(p4).lower()
    return respuesta == "si"

def pedir_tipo_ayuda():
    p6 = "¿Qué tipo de ayuda necesitas? "
    return input(p6).lower()

def confirmar_seguridad():
    p5 = "¿Estás seguro/a? "
    respuesta = input(p5).lower()
    return respuesta == "si"

def mostrar_numeros(tipo_ayuda, nom, despedida=True):
    if tipo_ayuda == "psicológica":
        print("Aquí tienes algunos números que podrían ayudarte:")
        print("024 Línea de atención a la conducta suicida.")
        print(" 016 delegación del gobierno contra la violencia de género.")
    else:
        print("Aquí tienes algunos números que podrían ayudarte:")
        print("112 número de emergencias.")
        print("935 72 11 10 Policía Local de Montornés del Vallés.")
        print("Espero que te hayan sido de ayuda. adios " + nom)

def flujo_principal():
    saludar()
    nom = pedir_nombre()

    preguntar_bienestar()
    if not preguntar_necesitas_algo(nom):
        return

    if preguntar_problema():
        if ofrecer_ayuda():
            tipo = pedir_tipo_ayuda()
            mostrar_numeros(tipo, nom, despedida=False)
        else:
            print("En ese caso yo no puedo ayudarte.")
            if not confirmar_seguridad():
                tipo = pedir_tipo_ayuda()
                mostrar_numeros(tipo, nom)
            else:
                print("en ese caso no puedo ayudarte, lo siento mucho. adios " + nom)
    else:
        print("que pases un buen dia adios " + nom)
        
###############################################################################
if __name__ == "__main__":
    flujo_principal()
