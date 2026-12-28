from rdflib import Graph
from queries import PREFIX, QUERIES

graph = Graph()
graph.parse("witcher3.ttl", format="turtle")

print("База знаний загружена")
print("Количество триплетов:", len(graph))

keys = list(QUERIES.keys())

while True:
    print("\nВыберите вопрос (0 — выход):")

    for i in range(len(keys)):
        question = QUERIES[keys[i]][0]
        print(f"{i + 1}. {question}")

    choice = input("\nНомер: ")

    if choice == "0":
        break

    if not choice.isdigit():
        print("Введите число")
        continue

    number = int(choice)

    if number < 1 or number > len(keys):
        print("Такого вопроса нет")
        continue

    key = keys[number - 1]
    question, query = QUERIES[key]

    result = graph.query(PREFIX + query)

    print("\nВопрос:", question)
    print("Ответ:")

    count = 0

    for row in result:
        for value in row:
            print(value, end=" | ")

        print()
        count += 1

    print("\nКоличество результатов:", count)
