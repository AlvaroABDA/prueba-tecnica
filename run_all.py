import main
import tratamiento

#------------
# ORQUESTADOR LIGERITO
#------------


if __name__ == "__main__":
    print("=== Iniciando carga de API a SANDBOX ===")
    main.run_main()

    print("=== Ejecutando transformación en INTEGRATION ===")
    tratamiento.execute()

    print("=== Hecho ===")