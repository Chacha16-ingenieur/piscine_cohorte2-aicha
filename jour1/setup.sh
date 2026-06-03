#!bin/bash
#1 Gestion du dossier ama_piscine
if [-d "ama_piscine"]; then
echo " ama_piscine exist "
else
mkdir ama_piscine
fi
cd ama_piscine
# 2 creation de l'arborescence
echo " creation des dossier "
mkdir -p jour1 jour2 jour3
touch jour1/notes.txt jour1/resultats_jour1.csv jour2/rapport.md
#3 Ecriture dans notes.txt
echo " AMA - Piscine Cohorte 2 - Jour 1"> jour1/notes.txt
echo -e " Etudiant : aicha\nDate : 01/06/2004\nStatu : En cours " >> jour1/notes.txt
cp jour1/notes.txt jour2/
cp jour1/notes.txt jour3/
# 4 verification de python et des librairies
echo " verification des systemes "
py --version
py -m pip list > jour1/librairies.txt
for lib in numpy scipy sympy; do
py -c "import $lib" &>/dev/null && echo "$lib : OK" || echo " $lib : MAQUANTE"
done
# 5 recaputulation final
echo "--- RESULTAT FINAL ---"
find .
cat jour1/notes.txt