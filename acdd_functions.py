def attrs_from_list(xds, meta_dict):
    """ Function to create attributes for xarray from dictionary after checking if it exists first

    Args:
        xds: xarray dataset 
        meta_dict; dictionary with kew value pairs equal to the metadata to be added

    Returns:
        the xds updated with metadata
    """

    #TODO: unit test and error handling (check type of the value to add)

    for key, value in meta_dict.items():
        if value == '': # do not add empty attributes
            continue
        
        # check if attr already exist
        if hasattr(xds.attrs, key):
            # the attribute exists, check if value is the same
            attr_value = xds.attrs.get(key)
            if isinstance(attr_value, list):
                #if value is a list check if the list is equal
                if set(attr_value) != set(value):
                    #if not equal join the two lists
                    new_list = list(set(attr_value + value))
                    print(f'{key} existed and is updatet to {new_list}')
                    xds.attrs[key]=new_list # add metadata to xds

            else:
                # check if value is the same, ask user which value to be used
                if attr_value != value:
                    # if not equal to the existing value prompt user to choose
                    print(f'Attribute {key} exists, but does not contain the same value.')
                    print('Replace the old with new?')
                    print(f'Old; {attr_value}')
                    print(f'New: {value}')
                    user_input = input()
                    if user_input.lower() == "yes" or user_input.lower() == "y":
                        print("Updating new metadata")
                        xds.attrs[key]=value # add metadata to xds
                    elif user_input.lower() == "no" or user_input.lower() == "n":
                        print("Keeping old metadata")
                    else:
                        print("Invalid input.")

        else:
            xds.attrs[key]=value # add metadata to xds
    
    return xds