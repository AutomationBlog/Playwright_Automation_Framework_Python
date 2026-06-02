from base.base_behave import BaseBehave

def before_scenario(context, scenario):
    context.base = BaseBehave()
    context.page = context.base.page
    context.base_url = context.base.base_url

def after_scenario(context, scenario):
    context.base.close()
