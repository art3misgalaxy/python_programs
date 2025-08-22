def generate_civic():
    print("\n" + "="*40)
    print("Stellaris Civic Generator")
    print("="*40 + "\n")
    
    # Basic Information
    civic_name = input("Enter civic name (e.g., 'resource_consensus'): ")
    description = input("Enter description (leave blank for default): ") or f"civic_{civic_name}_effects"
    negative_desc = input("Enter negative description (leave blank for default): ") or f"civic_{civic_name}_neg_effects"
    weight = input("Enter random weight (default 5): ") or "5"
    
    # Authority Requirement
    print("\nAuthority Requirements:")
    authority = input("Required authority (e.g., 'democratic'): ") or "democratic"
    
    # Civic Exclusions
    excluded_civics = []
    while True:
        civic = input("Add excluded civic (leave blank when done): ")
        if not civic: break
        excluded_civics.append(civic)
    
    # Ethic Rules
    print("\nEthic Requirements:")
    ethic_rules = []
    while True:
        print("\nAdd new ethic rule group:")
        rule_type = input("Rule type (OR/NOR): ").upper()
        if not rule_type: break
        
        tooltip = input("Tooltip key (e.g., 'fanatic_libertarian'): ")
        ethics = input("Ethics (comma separated, e.g., 'materialist,pacifist'): ").split(',')
        
        ethic_rules.append({
            'type': rule_type,
            'tooltip': tooltip,
            'values': [e.strip() for e in ethics]
        })
    
    # Modifiers
    print("\nModifiers:")
    modifiers = {}
    while True:
        key = input("Modifier key (e.g., 'planet_stability_add'): ")
        if not key: break
        value = input(f"Value for {key}: ")
        modifiers[key] = value
    
    # Generate the civic
    output = []
    
    # Header
    output.append(f"civic_{civic_name} = {{")
    
    # Potential Block
    output.append("\tpotential = {")
    output.append("\t\tethics = {")
    output.append("\t\t\tNOT = {")
    output.append("\t\t\t\tvalue = ethic_gestalt_consciousness")
    output.append("\t\t\t}")
    output.append("\t\t}")
    output.append("\t}")
    
    # Possible Block
    output.append("\tpossible = {")
    output.append(f"\t\tauthority = {{")
    output.append(f"\t\t\tvalue = auth_{authority}")
    output.append("\t\t}")
    
    if excluded_civics:
        output.append("\t\tcivics = {")
        output.append("\t\t\tNOT = {")
        for civic in excluded_civics:
            output.append(f"\t\t\t\tvalue = civic_{civic}")
        output.append("\t\t\t}")
        output.append("\t\t}")
    
    if ethic_rules:
        output.append("\t\tethics = {")
        for rule in ethic_rules:
            output.append(f"\t\t\t{rule['type']} = {{")
            output.append(f"\t\t\t\ttext = civic_tooltip_{rule['tooltip']}")
            for value in rule['values']:
                output.append(f"\t\t\t\tvalue = ethic_{value}")
            output.append("\t\t\t}")
        output.append("\t\t}")
    output.append("\t}")
    
    # Random Weight
    output.append("\trandom_weight = {")
    output.append(f"\t\tbase = {weight}")
    output.append("\t}")
    
    # Descriptions
    output.append(f"\tdescription = \"{description}\"")
    if negative_desc:
        output.append(f"\tnegative_description = \"{negative_desc}\"")
    
    # Modifiers
    if modifiers:
        output.append("\tmodifier = {")
        for key, value in modifiers.items():
            output.append(f"\t\t{key} = {value}")
        output.append("\t}")
    
    output.append("}\n")
    
    # Write to file
    filename = f"civic_{civic_name}.txt"
    with open(filename, 'w') as f:
        f.write('\n'.join(output))
    
    print(f"\nSuccessfully created {filename}")

# Main program
if __name__ == "__main__":
    while True:
        generate_civic()
        if input("\nCreate another civic? (y/n): ").lower() != 'y':
            break