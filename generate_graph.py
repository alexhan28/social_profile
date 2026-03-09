from src.graph_generator import PersonaGraphGenerator


def main() -> None:
    generator = PersonaGraphGenerator(
        input_path="data/network_seed.json",
        output_path="output/persona_network.html",
    )
    generator.build()
    print("Graph generated: output/persona_network.html")


if __name__ == "__main__":
    main()
