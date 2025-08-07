#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de inicialização do Organizador de Despesas Pessoais
Permite escolher entre interface CLI ou GUI
"""

import sys
import os

def verificar_dependencias():
    """Verifica se todas as dependências estão instaladas"""
    try:
        import sqlite3
        print("✅ SQLite3: OK")
    except ImportError:
        print("❌ SQLite3: Não disponível")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("✅ Matplotlib: OK")
    except ImportError:
        print("❌ Matplotlib: Não instalado")
        print("💡 Instale com: pip install matplotlib")
        return False
    
    try:
        import tkinter as tk
        print("✅ Tkinter: OK")
    except ImportError:
        print("❌ Tkinter: Não disponível (pode ser necessário instalar python3-tk)")
        print("💡 Linux: sudo apt install python3-tk")
        print("💡 Windows/Mac: Já deve vir com Python")
    
    return True

def mostrar_menu_inicial():
    """Mostra menu de escolha da interface"""
    print("\n" + "="*60)
    print("💰 ORGANIZADOR INTELIGENTE DE DESPESAS PESSOAIS")
    print("="*60)
    print("🎯 Controle seus gastos e atinja suas metas financeiras!")
    print("\n📋 Escolha a interface:")
    print("1. 🖥️  Interface Gráfica (GUI) - Recomendado")
    print("2. 💻 Interface de Linha de Comando (CLI)")
    print("3. ℹ️  Informações do Sistema")
    print("4. 🛠️  Verificar Dependências")
    print("0. 🚪 Sair")
    print("-"*60)

def mostrar_informacoes():
    """Mostra informações sobre o sistema"""
    print("\n" + "="*60)
    print("📊 INFORMAÇÕES DO SISTEMA")
    print("="*60)
    
    print(f"🐍 Python: {sys.version}")
    print(f"💻 Plataforma: {sys.platform}")
    print(f"📁 Diretório atual: {os.getcwd()}")
    
    # Verificar arquivos necessários
    arquivos_necessarios = [
        'database.py',
        'expense_manager.py', 
        'chart_generator.py',
        'report_generator.py',
        'main.py',
        'gui.py'
    ]
    
    print(f"\n📁 ARQUIVOS DO SISTEMA:")
    for arquivo in arquivos_necessarios:
        if os.path.exists(arquivo):
            print(f"✅ {arquivo}")
        else:
            print(f"❌ {arquivo} - ARQUIVO FALTANDO!")
    
    # Verificar pastas criadas
    print(f"\n📂 PASTAS DE SAÍDA:")
    for pasta in ['graficos', 'relatorios']:
        if os.path.exists(pasta):
            arquivos = len([f for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta, f))])
            print(f"📁 {pasta}/: {arquivos} arquivos")
        else:
            print(f"📂 {pasta}/: será criada automaticamente")
    
    # Verificar banco de dados
    if os.path.exists('despesas.db'):
        tamanho = os.path.getsize('despesas.db')
        print(f"🗄️ despesas.db: {tamanho} bytes")
    else:
        print(f"🗄️ despesas.db: será criado automaticamente")

def executar_gui():
    """Executa a interface gráfica"""
    try:
        print("\n🚀 Iniciando interface gráfica...")
        import gui
        gui.main()
    except ImportError as e:
        print(f"❌ Erro ao importar GUI: {e}")
        print("💡 Verifique se todos os arquivos estão presentes")
    except Exception as e:
        print(f"❌ Erro na GUI: {e}")

def executar_cli():
    """Executa a interface de linha de comando"""
    try:
        print("\n🚀 Iniciando interface CLI...")
        import main
        main.main()
    except ImportError as e:
        print(f"❌ Erro ao importar CLI: {e}")
        print("💡 Verifique se todos os arquivos estão presentes")
    except Exception as e:
        print(f"❌ Erro na CLI: {e}")

def main():
    """Função principal"""
    print("🎉 Bem-vindo ao Organizador de Despesas Pessoais!")
    
    while True:
        try:
            mostrar_menu_inicial()
            opcao = input("Digite sua opção: ").strip()
            
            if opcao == '1':
                if verificar_dependencias():
                    executar_gui()
                else:
                    print("\n❌ Dependências faltando. Instale os pacotes necessários.")
                    input("Pressione ENTER para continuar...")
            
            elif opcao == '2':
                if verificar_dependencias():
                    executar_cli()
                else:
                    print("\n❌ Dependências faltando. Instale os pacotes necessários.")
                    input("Pressione ENTER para continuar...")
            
            elif opcao == '3':
                mostrar_informacoes()
                input("\nPressione ENTER para continuar...")
            
            elif opcao == '4':
                print("\n🔍 VERIFICANDO DEPENDÊNCIAS...")
                print("-" * 40)
                if verificar_dependencias():
                    print("\n✅ Todas as dependências estão instaladas!")
                else:
                    print("\n❌ Algumas dependências estão faltando.")
                    print("💡 Execute: pip install -r requirements.txt")
                input("\nPressione ENTER para continuar...")
            
            elif opcao == '0':
                print("\n👋 Obrigado por usar o Organizador de Despesas!")
                print("💰 Lembre-se: controle financeiro é a chave do sucesso!")
                break
            
            else:
                print("❌ Opção inválida! Tente novamente.")
                input("Pressione ENTER para continuar...")
        
        except KeyboardInterrupt:
            print("\n\n👋 Saindo do programa...")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            print("Tente novamente ou verifique a instalação.")
            input("Pressione ENTER para continuar...")

if __name__ == "__main__":
    main()