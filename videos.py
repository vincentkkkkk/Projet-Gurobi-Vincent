import sys
from solver_gurobi import solve_exact
from read_instance import read_instance


def generate_solution_text(x, V, C):
    """
    Génère le contenu du fichier videos.out dans le format HashCode 2017.
    """
    lines = []
    lines.append(str(C))  # L = nombre de caches

    for c in range(C):
        stored = []
        for v in range(V):
            try:
                if x[v, c].X > 0.5:
                    stored.append(str(v))
            except:
                pass
        line = str(c) + (" " + " ".join(stored) if stored else "")
        lines.append(line)

    return "\n" + "\n".join(lines) + "\n"


def main():

    # -----------------------------
    # Sélection du dataset
    # -----------------------------
    if len(sys.argv) >= 2:
        dataset_path = sys.argv[1]    # chemin donné en argument
    else:
        dataset_path = "example.in"   # chemin par défaut pour tes tests

    print(f"📥 Dataset utilisé : {dataset_path}")

    # Charger données
    V, E, R, C, X, video_size, LD, connections, requests = read_instance(dataset_path)
    print("✔ Données chargées.")

    # Résolution
    print("🚀 Construction et résolution du modèle Gurobi…")
    model, x, y = solve_exact(dataset_path)

    print("✔ Modèle résolu.")
    print(f"  - Objectif optimal = {model.objVal}")
    print(f"  - Variables totales = {model.NumVars}")
    print(f"  - Contraintes totales = {model.NumConstrs}")

    # Export MPS
    model.write("videos.mps")
    print("📄 Fichier généré : videos.mps")

    # Export solution
    solution_text = generate_solution_text(x, V, C)
    with open("videos.out", "w", encoding="utf-8") as f:
        f.write(solution_text)

    print("📄 Fichier généré : videos.out")
    print("🎉 Terminé !")


if __name__ == "__main__":
    main()
