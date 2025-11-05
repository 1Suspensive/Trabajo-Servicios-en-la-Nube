import json
import os
import psycopg2

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))

        nombre = body.get('nombre')
        apellido = body.get('apellido')
        fecha_nacimiento = body.get('fecha_nacimiento')
        direccion = body.get('direccion')
        correo = body.get('correo_electronico')
        carrera = body.get('carrera')

        if not all([nombre, apellido, fecha_nacimiento, direccion, correo, carrera]):
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "Faltan campos obligatorios"})
            }

        conn = psycopg2.connect(
            host=os.environ['DB_HOST'],
            port=os.environ['DB_PORT'],
            dbname=os.environ['DB_NAME'],
            user=os.environ['DB_USER'],
            password=os.environ['DB_PASSWORD']
        )

        cur = conn.cursor()

        cur.execute("""
            INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento, direccion, correo_electronico, carrera)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (nombre, apellido, fecha_nacimiento, direccion, correo, carrera))

        conn.commit()
        cur.close()
        conn.close()

        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"message": "Datos guardados con exito"})
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            "statusCode": 500,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"message": f"Error al guardar datos: {str(e)}"})
        }
