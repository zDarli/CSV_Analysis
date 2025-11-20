def build_performance_report(rows):
    stats = {}

    for r in rows:
        position = r["position"]
        performance = float(r["performance"])

        if position not in stats:
            stats[position] = []

        stats[position].append(performance)

    result = []
    for pos,values in stats.items():
        avg = sum(values)/len(values)
        result.append({"position": pos, "performance": round(avg,2)})

    return sorted(result, key=lambda x: x["performance"], reverse=True)