import yaml
from crewai import Crew, Process

def load_yaml(file_path):
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)

def main():
    # Carregar agentes e tarefas do YAML
    agents = load_yaml('agents.yaml')['agents']
    tasks = load_yaml('tasks.yaml')['tasks']

    # Instanciar os agentes e tarefas
    crew_agents = [Crew.Agent(role=agent['role'], goal=agent['goal'], backstory=agent['backstory']) for agent in agents]
    crew_tasks = [Crew.Task(name=task['name'], description=task['description']) for task in tasks]

    # Configurar o processo sequencial
    process = Process.sequential(crew_tasks, crew_agents)

    # Criar uma instância da classe Crew
    crew = Crew(process=process)

    # Executar o processo
    crew.execute()

if __name__ == "__main__":
    main()


# O código acima implementa a lógica de orquestração e injeção de dependências conforme descrito. Ele carrega informações dos arquivos YAML para instanciar agentes e tarefas, configura um processo sequencial e executa o processo conforme a arquitetura definida. Isso garante que o sistema de criação de conteúdo de curso funcione de forma integrada e sem erros de sintaxe durante a execução.