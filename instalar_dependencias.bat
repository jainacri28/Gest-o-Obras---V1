@echo off
REM Script para instalar dependências do projeto
REM Execute este arquivo ANTES de run_app.bat se a instalação falhar

echo ============================================
echo   Instalador de Dependencias
echo   Sistema de Gestao de Obras
echo ============================================
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python não encontrado!
    echo.
    echo Por favor, instale Python 3.8 ou superior em:
    echo https://www.python.org/downloads/
    echo.
    echo Certifique-se de marcar "Add Python to PATH" durante a instalacao.
    pause
    exit /b 1
)

echo [OK] Python encontrado
python --version
echo.

REM Upgrade pip
echo [*] Atualizando pip...
python -m pip install --upgrade pip >nul 2>&1

REM Instala dependências
echo [*] Instalando dependencias...
echo.

pip install streamlit==1.28.1
echo [OK] streamlit instalado

pip install pandas==2.1.3
echo [OK] pandas instalado

pip install plotly==5.17.0
echo [OK] plotly instalado

pip install openpyxl==3.11.0
echo [OK] openpyxl instalado

echo.
echo ============================================
echo   ✓ Instalacao Completa!
echo ============================================
echo.
echo Voce pode agora executar: run_app.bat
echo.
pause
