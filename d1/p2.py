



def file_loader():
    # input_file = "test_input.txt"
    input_file = "input.txt"
    with open(input_file, "r") as file:
        ids = file.read().splitlines()

    return ids

def find_common_ids(top_k_common, id_list):
    found: dict[str, int] = {}
    for id in id_list:
        dict_val: str = found.get(id)
        if dict_val:
            found.update({id : dict_val + 1})
        else:
            found[id] = 1


    # sort the dict
    sorted_ids = dict(sorted(found.items(), key=lambda item: item[1], reverse=False))
    sorted_items = sorted_ids.items()
    print(f"sorted first {sorted_items}")

    # assemble top k
    topk_dict = dict(list(sorted_items)[:top_k_common])
    # topk_dict = sorted_ids.fromkeys(sorted_items[0][0], sorted_items[1][0], sorted_items[2][0])
    # just loop over range for sorted items. for x in (o..2)?

    return topk_dict
          


if __name__ == "__main__":
    print(f"P1")
    input = file_loader()
    top_ids = find_common_ids(3, input)
    product = 1
    for id in top_ids.items():
        print (f"product {product}, and will mult by {id[1]}")
        product = product * int(id[0])

    print(f"product: {product}")
