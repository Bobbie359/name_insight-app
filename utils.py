def format_result(data):
    if data["age"] is None:
        return "Not enough data for this name"

    return (
        f'Name: {data["name"]}\n'
        f'Predicted Age: {data["age"]}\n'
        f'Records: {data["count"]}\n'
    )