from owlready2 import *

ontology = get_ontology("social_media_ontology.owl").load()

property_map = {
    "has_net_worth": {"domain": ["Organization"], "range": ["Money"]},
    "located_in": {"domain": ["Organization"], "range": ["Location"]},
    "reported_on_date": {"domain": ["Organization"], "range": ["Date"]},
    "who_is_a_or_an": {"domain": ["Person"], "range": ["Group"]},
    "used_social_media_for_or_at": {"domain": ["Person"], "range": ["Time"]},
    "affiliated_with": {"domain": ["Person", "Group"], "range": ["Organization"]},
    "percent_affected": {"domain": ["Person", "Group"], "range": ["Percent"]},
    "is_a_member_of": {"domain": ["Person"], "range": ["Organization"]},
    "affected_by": {"domain": ["Group", "Organization"], "range": ["Law"]},
    "has_followers": {"domain": ["Organization"], "range": ["Quantity"]}
}

individuals = list(ontology.individuals())

for ind in individuals:
    ind_classes = [cls.name for cls in ind.is_a]

    for prop_name, rules in property_map.items():
        prop_list = list(ontology.search(iri="*" + prop_name))
        if not prop_list:
            print(f"Property '{prop_name}' not found. Skipping.")
            continue
        prop = prop_list[0]

        if any(cls in rules["domain"] for cls in ind_classes):
            for target in individuals:
                target_classes = [cls.name for cls in target.is_a]
                if any(cls in rules["range"] for cls in target_classes):
                    prop[ind].append(target)

ontology.save(file="social_media_ontology_mapped.owl", format="rdfxml")
print(" Ontology saved as social_media_ontology_mapped.owl")
