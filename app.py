# app.py (Versión Gratuita y Simulada)
import os
# Ya no es necesario dotenv ni load_dotenv

# Importamos la clase para simular un LLM

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms.fake import FakeListLLM


# 1. Definir el modelo (LLM) como un simulador
# Definimos una lista de respuestas que el LLM 'devolverá' secuencialmente.
respuestas_falsas = [
    "Hola, soy un desarrollador backend simulado. Uso LangChain para probar la lógica de mis aplicaciones. ¡La prueba ha sido un éxito!"
]
llm = FakeListLLM(responses=respuestas_falsas)


# 2. Definir el Prompt (plantilla de la instrucción) - Sin cambios
prompt = ChatPromptTemplate.from_template(
    "Escribe un breve saludo y preséntate como un {rol} que usa LangChain para {tarea}. Responde en español."
)

# 3. Conectar los componentes (LCEL)
# Añadimos StrOutputParser para obtener una salida limpia.
chain = prompt | llm | StrOutputParser()


# 4. Ejecutar la cadena
print("--- Iniciando la aplicación LangChain (MODO SIMULACIÓN) ---")
response = chain.invoke({
    "rol": "desarrollador backend",
    "tarea": "automatizar flujos de trabajo con LLMs"
})


# 5. Imprimir la respuesta
print("\n[Respuesta del LLM SIMULADO]:")
# Usamos 'response' directamente porque StrOutputParser ya limpió la salida
print(response) 
print("\n--- Aplicación finalizada ---")