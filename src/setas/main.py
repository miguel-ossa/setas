#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from setas.crew import Setas

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

requirements="""
Un sistema dicotómico de búsqueda de setas que usará una API para permitir
al usuario identificar especímenes mediante preguntas a las que deberá
responder SI/NO, hasta que el modelo pueda dilucidar exactamente de qué
seta se trata.
El sistema debe permitir a los usuarios iniciar una nueva búsqueda, que le
irá haciendo preguntas dicotómicas hasta que al final pueda presentarle
la seta o setas que coincidan con la búsqueda.
Cuando se haya identificado correctamente una seta mediante las preguntas
de la búsqueda dicotómica, se le ofrecerá al usuario la posibilidad de 
guardar el resultado para que luego pueda consultarlo más tarde. 
El resultado incluirá el nombre de la seta y todas sus características.
El sistema implementará la posibilidad de listar cada uno de los resultados
previamente obtenidos por el usuario mediante búsquedas.
El sistema implementará la posibilidad de listar todas las setas almacenadas
en la base de datos.
El sistema cargará su propia base de datos con una serie de datos de prueba,
para que se pueda verificar la implementación.
"""
module_name="setas.py"
class_name="Seta"

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year)
    }

    try:
        Setas().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        Setas().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        Setas().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        Setas().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = Setas().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
