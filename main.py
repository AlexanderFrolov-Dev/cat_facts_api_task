import requests
import math

def main():
    try:
        first_page_url = "https://catfact.ninja/facts"
        response = requests.get(first_page_url)
        response.raise_for_status()
        data = response.json()
        
        total_facts = data['total']
        facts_per_page = data['per_page']
        print(f"Всего фактов: {total_facts}, на странице: {facts_per_page}")
        
        last_page_number = math.ceil(total_facts / facts_per_page)
        print(f"Номер последней страницы: {last_page_number}")
        
        last_page_url = "https://catfact.ninja/facts"
        params = {'page': last_page_number}
        last_page_response = requests.get(last_page_url, params=params)
        last_page_response.raise_for_status()

        last_page_data = last_page_response.json()
        facts_list = last_page_data['data']
        
        shortest_length = float('inf')
        shortest_fact = None

        for fact in facts_list:
            current_length = len(fact['fact'])
            
            if current_length < shortest_length:
                shortest_length = current_length
                shortest_fact = fact

        if shortest_fact is not None:
            print(f"\nСамый короткий факт на последней странице ({last_page_number}):")
            print(f"Факт: '{shortest_fact['fact']}'")
            print(f"Длина: {shortest_length} символов.")
        else:
            print("На последней странице нет фактов.")

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
    except KeyError as e:
        print(f"Ключ не найден: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()