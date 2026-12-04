import os

dossier_icones = "groups"
fichiers = sorted([f for f in os.listdir(dossier_icones) if f.endswith(".svg")])

colonnes = 4
taille_carte = 100
espacement = 20
marge = 30

lignes = (len(fichiers) + colonnes - 1) // colonnes
largeur_totale = marge * 2 + colonnes * taille_carte + (colonnes - 1) * espacement
hauteur_totale = marge * 2 + 40 + lignes * taille_carte + (lignes - 1) * espacement

svg = [
    f'<svg xmlns="http://w3.org" viewBox="0 0 {largeur_totale} {hauteur_totale}">',
    '  <rect width="100%" height="100%" fill="#f8fafc" />',
    f'  <text x="{marge}" y="40" font-family="sans-serif" font-size="18" font-weight="bold" fill="#0f172a">Plaquette ({len(fichiers)} icônes)</text>'
]

for index, fichier in enumerate(fichiers):
    col = index % colonnes
    lig = index // colonnes
    x = marge + col * (taille_carte + espacement)
    y = marge + 40 + lig * (taille_carte + espacement)
    nom = os.path.splitext(fichier)[0]
    
    svg.append(f'  <g transform="translate({x}, {y})">')
    svg.append(f'    <rect width="{taille_carte}" height="{taille_carte}" rx="8" fill="#ffffff" stroke="#e2e8f0" />')
    svg.append(f'    <image href="{dossier_icones}/{fichier}" x="26" y="18" width="48" height="48" />')
    svg.append(f'    <text x="50" y="85" font-family="sans-serif" font-size="10" text-anchor="middle" fill="#64748b">{nom}</text>')
    svg.append('  </g>')

svg.append('</svg>')

with open("plaquette.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(svg))

