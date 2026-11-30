from .model import Graph
from .operations import SearchOperation, FilterOperation
from .exceptions import InvalidAttributeTypeError


class GraphCLI:
    def __init__(self, graph: Graph):
        self.original_graph = graph
        self.current_graph = graph

    def run(self):
        print("Graph CLI")
        print("Type 'help' to see available commands.")

        while True:
            try:
                command = input("graph> ").strip()

                if not command:
                    continue

                if not self.execute(command):
                    break

            except (ValueError, InvalidAttributeTypeError) as error:
                print(f"Error: {error}")

    def execute(self, command: str) -> bool:
        parts = command.split(maxsplit=1)
        action = parts[0].lower()
        argument = parts[1].strip() if len(parts) > 1 else ""

        if action in ("exit", "quit"):
            print("Exiting CLI...")
            return False

        elif action == "help":
            self.show_help()

        elif action == "show":
            self.show_graph()

        elif action == "nodes":
            self.show_nodes()

        elif action == "edges":
            self.show_edges()

        elif action == "search":
            self.search(argument)

        elif action == "filter":
            self.filter(argument)

        elif action == "reset":
            self.reset()

        else:
            print(f"Unknown command: {action}")
            print("Type 'help' to see available commands.")

        return True

    def show_help(self):
        print("""
Available commands:

  show                  Display graph statistics
  nodes                 Display all current nodes
  edges                 Display all current edges
  search <text>         Search node attributes
  filter <expression>  Filter nodes using an expression
  reset                 Restore the original graph
  help                  Show available commands
  exit                  Exit the CLI

Examples:

  search John
  search name
  filter age >= 18
  filter city == Belgrade
""")

    def show_graph(self):
        print(f"Nodes: {len(self.current_graph.nodes)}")
        print(f"Edges: {len(self.current_graph.edges)}")
        print(f"Directed: {self.current_graph.directed}")

    def show_nodes(self):
        if not self.current_graph.nodes:
            print("No nodes in the current graph.")
            return

        for node in self.current_graph.nodes.values():
            print(f"Node ID: {node.id}")
            print(f"Attributes: {dict(node.attributes)}")
            print("-" * 30)

    def show_edges(self):
        if not self.current_graph.edges:
            print("No edges in the current graph.")
            return

        for edge in self.current_graph.edges.values():
            print(
                f"Edge ID: {edge.id} | "
                f"{edge.source} -> {edge.target} | "
                f"Attributes: {dict(edge.attributes)}"
            )

    def search(self, query: str):
        if not query:
            print("Usage: search <text>")
            return

        operation = SearchOperation(query)
        self.current_graph = operation.apply(self.current_graph)

        print(f"Search completed. Found {len(self.current_graph.nodes)} nodes.")

    def filter(self, expression: str):
        if not expression:
            print("Usage: filter <attribute> <comparator> <value>")
            return

        operation = FilterOperation(expression)
        self.current_graph = operation.apply(self.current_graph)

        print(f"Filter completed. Found {len(self.current_graph.nodes)} nodes.")

    def reset(self):
        self.current_graph = self.original_graph
        print("Graph restored to its original state.")


def run_cli(graph: Graph):
    cli = GraphCLI(graph)
    cli.run()

if __name__ == "__main__" :
    run_cli(Graph(False))
