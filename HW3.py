def group_numbers(nums: list) -> dict:
    """

    :param nums: list of numbers
    :return: dictionary with keys:
             "positive", "negative", "zero"
             and lists of numbers for each category
    """
    num_dict = {
        "positive": [],
        "negative": [],
        "zero": []
    }
    for i in nums:
        if i > 0:
            num_dict["positive"].append(i)
        elif i < 0:
            num_dict["negative"].append(i)
        else:
            num_dict["zero"].append(i)
    return num_dict

nums = [4, -2, 0, 7, -5, 3]
print(group_numbers(nums))