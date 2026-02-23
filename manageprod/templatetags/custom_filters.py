from django import template

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css_class):
    return field.as_widget(attrs={'class': css_class})

@register.filter
def div(value, arg):
    return value // arg

@register.filter
def mod(value, arg):
    return value % arg

@register.filter
def divisibleby(value, arg):
    return value % arg == 0

@register.simple_tag
def get_produit_or_categorie(item):
    return item.produit.nom if item.produit else item.categorie.nom

@register.filter
def get_eclosion_field_presence(grouped_eclosion, field_name):
    """
    Check if any eclosion in grouped_eclosion has the specified field_name populated.
    """
    for groupe, eclosions in grouped_eclosion.items():
        for eclosion in eclosions:
            if has_field(eclosion, field_name):
                return True
    return False

@register.filter
def has_malades(grouped_data):
    """
    Filter to check if grouped_data contains the field 'nombremalades' in any item.
    """
    for group, items in grouped_data.items():
        for item in items:
            if hasattr(item, 'nombremalades'):
                return True
    return False

@register.filter
def has_morts(grouped_data):
    """
    Filter to check if grouped_data contains the field 'nombremorts' in any item.
    """
    for group, items in grouped_data.items():
        for item in items:
            if hasattr(item, 'nombremorts'):
                return True
    return False

@register.filter
def has_observations(grouped_data):
    """
    Filter to check if grouped_data contains the field 'observations' in any item.
    """
    for group, items in grouped_data.items():
        for item in items:
            if hasattr(item, 'observations'):
                return True
    return False

@register.filter
def has_field(eclosion, field_name):
    """
    Check if the eclosion object has the specified field populated.
    """
    return hasattr(eclosion, field_name) and getattr(eclosion, field_name) is not None

@register.filter
def get_field(eclosion, field_name):
    """
    Get the value of the specified field from the eclosion object.
    """
    return getattr(eclosion, field_name)


@register.filter(name='attr')
def set_attr(field, attr):
    attrs = {}
    definition = attr.split('=')
    if len(definition) >= 2:
        attrs[definition[0]] = '='.join(definition[1:])
    else:
        attrs[definition[0]] = True
    return field.as_widget(attrs=attrs)