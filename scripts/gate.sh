#!/usr/bin/env bash
# Gate projektu — składnia + testy, które istnieją. Bez instalowania niczego.
set -u
# Hooki git startuja z okrojonym PATH — uzupelniamy typowe lokalizacje narzedzi.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
# Uv cache often lives in a read-only home cache; keep a local one.
export UV_CACHE_DIR="${UV_CACHE_DIR:-$PWD/.uv-cache}"
fail=0
files=$(git ls-files)
# git ls-files nie widzi pracy przed commitem — lint i typy musza ja lapac.
py_now=$(find . -type f -name '*.py' -not -path './.venv/*' -not -path './node_modules/*' \
         -not -path './.git/*' -not -path '*/__pycache__/*' 2>/dev/null | wc -l | tr -d ' ')

echo "· Python"
py=$(printf '%s\n' "$files" | grep -E '\.py$' || true)
if [ -n "$py" ]; then
  while IFS= read -r f; do
    python3 - "$f" <<'PY' || fail=1
import sys
p = sys.argv[1]
compile(open(p, encoding="utf-8").read(), p, "exec")
PY
  done <<< "$py"
fi

echo "· PHP"
phpf=$(printf '%s\n' "$files" | grep -E '\.php$' || true)
if [ -n "$phpf" ] && command -v php >/dev/null 2>&1; then
  while IFS= read -r f; do
    php -l "$f" >/dev/null || fail=1
  done <<< "$phpf"
fi

echo "· Node"
if [ -f package.json ]; then
  npm test --if-present --silent || fail=1
  npm run lint --if-present --silent || fail=1
fi

echo "· lint (Python)"
if [ "${py_now:-0}" -gt 0 ]; then
  # ruff: z PATH, z .venv albo przez uvx. Brak narzedzia = pomijamy (nie blokuje PHP/JS).
  if command -v ruff >/dev/null 2>&1; then
    ruff check . || fail=1
  elif [ -x .venv/bin/ruff ]; then
    .venv/bin/ruff check . || fail=1
  elif command -v uvx >/dev/null 2>&1; then
    uvx ruff check . || fail=1
  else
    echo "   · ruff niedostepny — lint pominiety (dodaj ruff do dev-zaleznosci)"
  fi
fi

echo "· typy (Python)"
if [ "${py_now:-0}" -gt 0 ] && [ -f pyproject.toml ]; then
  if command -v mypy >/dev/null 2>&1; then
    mypy . || fail=1
  elif command -v ty >/dev/null 2>&1; then
    ty check . || fail=1
  else
    echo "   · mypy/ty niedostepne — sprawdzanie typow pominiete"
  fi
fi

echo "· testy (kod bez testow = blad)"
kod=$(find src -type f \( -name '*.py' -o -name '*.php' -o -name '*.js' -o -name '*.ts' \) \
      -not -path '*/node_modules/*' -not -path '*/__pycache__/*' 2>/dev/null | wc -l | tr -d ' ')
testy=$(find tests -type f \( -name 'test_*.py' -o -name '*_test.py' -o -name '*.test.js' -o -name '*.test.ts' -o -name '*Test.php' \) \
      -not -path '*/node_modules/*' 2>/dev/null | wc -l | tr -d ' ')
if [ "$kod" -gt 0 ] && [ "$testy" -eq 0 ]; then
  echo "   ✗ jest $kod plik(ow) kodu w src/, ale zero testow w tests/"
  echo "     Zasada: nowy kod = test. Bez testu bramka jest czerwona (AGENTS.md, sekcja Testy)."
  fail=1
elif [ "$kod" -gt 0 ]; then
  echo "   OK: $kod plik(ow) kodu, $testy plik(ow) testow"
fi

echo "· testy: uruchomienie"
if [ -f pyproject.toml ] && command -v pytest >/dev/null 2>&1; then
  pytest -q || fail=1
elif [ "${testy:-0}" -gt 0 ]; then
  echo "   pytest niedostepny — unittest (biblioteka standardowa)"
  # -t . wymaga, by tests/ było pakietem (__init__.py); bez -t działa zawsze.
  PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py' || fail=1
elif [ "${kod:-0}" -gt 0 ]; then
  echo "   ✗ jest kod, sa pliki testow, ale nie ma czym ich uruchomic (pytest/unittest)" ; fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "✗ gate: błędy powyżej"
  exit 1
fi
echo "✓ gate: czysto"
