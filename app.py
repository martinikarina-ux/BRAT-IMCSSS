import os
import json
from datetime import datetime

# --- CONFIGURAÇÕES DE ESTÉTICA BRAT ---
# Códigos ANSI para as cores no terminal
VERDE_BRAT = "\033[1;30;42m"  # Fundo verde limão, texto preto e negrito
RESET = "\033[0m"              # Reseta as cores para o padrão do terminal
NEGRITO = "\033[1m"

NOME_ARQUIVO = "brat_imc_history.json"

def carregar_historico():
    """Carrega o histórico do arquivo JSON. Se não existir, retorna uma lista vazia."""
    if os.path.exists(NOME_ARQUIVO):
        try:
            with open(NOME_ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def salvar_no_historico(imc, status, emoji):
    """É o arquivista. Salva o novo recorde e mantém apenas os 5 mais recentes."""
    historico = carregar_historico()
    
    # Cria o novo registro com a data atual
    novo_registro = {
        "data": datetime.now().strftime("%d/%m"),
        "imc": imc,
        "status": status,
        "emoji": emoji
    }
    
    # Coloca no topo da lista
    historico.insert(0, novo_registro)
    
    # Mantém apenas os 5 últimos
    historico = historico[:5]
    
    with open(NOME_ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=4, ensure_ascii=False)

def atualizar_tela_historico():
    """É o painel de recados. Limpa a tela e exibe o título e o histórico."""
    os.system('cls' if os.name == 'nt' else 'clear') # Limpa o terminal
    
    print("========================================")
    print(f"{VERDE_BRAT}                brat imc                {RESET}")
    print("========================================")
    print("\n📜 histórico de picos:")
    
    historico = carregar_historico()
    
    if not historico:
        print("  ℹ️ vazio... nenhum pico registrado ainda.")
    else:
        for item in historico:
            print(f"  🗓️ {item['data']} ➡️ imc: {item['imc']} | {item['emoji']} {item['status']}")
            
    print("\n----------------------------------------")

def calcular_imc(peso, altura):
    """É o cérebro. Calcula o IMC, define a categoria, emoji e o conselho."""
    imc = round(peso / (altura ** 2), 1)
    
    # Define a categoria e a estética com base no resultado
    if imc < 18.5:
        status = "abaixo do peso"
        emoji = "🪫"
        conselho = "energia baixa! foca em se alimentar bem pra aguentar a fritação. 🔋"
    elif 18.5 <= imc < 25:
        status = "peso normal"
        emoji = "🔋"
        conselho = "clubber saudável! tudo certo, mantenha o ritmo e quebre tudo na pista. 🏎️"
    elif 25 <= imc < 30:
        status = "sobrepeso"
        emoji = "⚡"
        conselho = "ritmo acelerado! dá uma segurada no drop e cuida do cardio pra não estufar. 🧊"
    else:
        status = "obesidade"
        emoji = "🚨"
        conselho = "alerta vermelho! dropa um pouco o ritmo e foca na saúde pra não dar pane no sistema. 🛑"
        
    return imc, status, emoji, conselho

def limpar_historico():
    """É a lixeira. Apaga o arquivo JSON e limpa o histórico do app."""
    if os.path.exists(NOME_ARQUIVO):
        os.remove(NOME_ARQUIVO)
    print(f"\n{NEGRITO}[Lixeira ativada: histórico resetado com sucesso!]{RESET}")

def main():
    while True:
        atualizar_tela_historico()
        
        # Entrada de dados do usuário
        try:
            peso_input = input("⚖️ insira seu peso (kg) ou digite 'L' para limpar o histórico: ").strip().lower()
            
            if peso_input == 'l':
                limpar_historico()
                input("\nPressione [Enter] para recomeçar...")
                continue
                
            peso = float(peso_input)
            altura = float(input("📏 insira sua altura (m): "))
        except ValueError:
            print(f"\n{NEGRITO}❌ erro: insira números válidos (ex: 70 e 1.75).{RESET}")
            input("\nPressione [Enter] para tentar de novo...")
            continue

        # Executa a lógica
        imc, status, emoji, conselho = calcular_imc(peso, altura)
        salvar_no_historico(imc, status, emoji)
        
        # Exibe o resultado na tela com o bloco verde característico
        print("\n========================================")
        print("✨ RESULTADO DO SEU PICO ✨")
        print("========================================")
        print(f"\n{emoji} imc: {imc} {emoji}")
        print(f"» status: {status.upper()} «\n")
        print(f"{VERDE_BRAT} {conselho} {RESET}\n")
        print("========================================")
        print("[Histórico atualizado e salvo com sucesso!]")
        
        # Menu de navegação para não fechar o terminal direto
        opcao = input("\nPressione [Enter] para novo cálculo ou 'Q' para sair: ").strip().lower()
        if opcao == 'q':
            print(f"\n{VERDE_BRAT} tchau, brat. se cuida na pista! 🏎️ {RESET}\n")
            break

if __name__ == "__main__":
    main()