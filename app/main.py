from app.graph.graph import build_graph

graph = build_graph()

inp_txt = input("Enter the Topic You Want to Summarize : ")

res = graph.invoke(
    {
        "Topic": inp_txt
    }
)

print(f"\n{'_'*40} TOPIC : {res['Title']} {'_'*40}\n")

print("Summary:")
print(res["summary"])

print("\nKey Points:")
for i in res["key_points"]:
    print("-", i)
