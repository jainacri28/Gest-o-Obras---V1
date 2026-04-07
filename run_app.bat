@echo off
REM Script para iniciar a aplicação de Gestão de Obras

echo ============================================
echo   Sistema de Gestão de Obras
echo   Iniciando aplicação...
echo ============================================
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Erro: Python não encontrado. Por favor, instale Python 3.8+
    pause
    exit /b 1
)

REM Verifica se requirements foi instalado
pip show streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo Instalando dependências...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo Erro ao instalar dependências
        pause
        exit /b 1
    )
)

REM Inicia a aplicação
echo.
echo Iniciando servidor Streamlit...
echo Abra http://localhost:8501 no seu navegador
echo.
streamlit run app.py

pause
