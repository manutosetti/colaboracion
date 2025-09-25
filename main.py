from robot_clases import RobotAsistente, Pantalla, ControlRemoto
def menu():
    robot = RobotAsistente("Assistant", "AS-2024")
    pantalla = Pantalla(12)
    control = ControlRemoto("CR-001")
    while True:
        print(f"\nControlar{robot.nombre}")
        print("1)encender robot")
        print("2)ver estado")
        print("3)hablar")
        print("4)mover robot")
        print("5)conectar pantalla")
        print("6)conectar control remoto")
        print("7)cargar batería")
        print("8)limpiar")
        print("9)patrullar")
        print("0)Salir")
        
        opcion = input("\nElige una opción: ")
        
        if opcion == "1":
            print(robot.encender())
        elif opcion == "2":
            print(robot.estado_robot())
        elif opcion == "3":
            mensaje = input("¿Qué debe decir el robot? ")
            print(robot.hablar(mensaje))
        elif opcion == "4":
            try:
                vel = int(input("Velocidad (km/h): "))
                print(robot.mover(vel))
            except:
                print("Velocidad inválida")
        elif opcion == "5":
            print(robot.conectar_pantalla(pantalla))
        elif opcion == "6":
            print(robot.conectar_control(control))
        elif opcion == "7":
            robot.bateria.cargar()
            print("Batería cargada al 100%")
        elif opcion == "8":
            print(robot.limpiar())
        elif opcion == "9":
            print(robot.patrullar())
        elif opcion == "0":
            print("chau")
            break
        else:
            print("Opción inválida")

menu()