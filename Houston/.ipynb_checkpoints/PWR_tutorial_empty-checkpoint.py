from cegalprizm.pythontool import PetrelConnection

# Start: PWR Description

from cegalprizm.pycoderunner import WorkflowDescription, DomainObjectsEnum

pwr_description = WorkflowDescription(name="PWR tutorial empty",
                                      category="Training workflows",
                                      description="Calculate Vsh",
                                      authors="author@company",
                                      version="1.0")

# End: PWR Description

# Establish Petrel connection
petrel = PetrelConnection(allow_experimental=True)
print("Connected to {}".format(petrel.get_current_project_name()))

print(parameters)


# Notebook way of getting objects
# Notebook way of getting objects
well = [i for i in petrel.wells if i.petrel_name == "15/9-F-12"][0]
gr = [log for log in well.logs if log.petrel_name == 'Gamma'][0]


df = gr.as_dataframe()
print('Collected well {}'.format(well.petrel_name))

# Vshale function
def calculate_vshale(df, gr):
    vshale = (gr-gr.min())/(gr.max()-gr.min())
    return vshale

df['vshale'] = calculate_vshale(df, df.Value)
Vsh_template = [el for el in petrel.templates if el.petrel_name == 'VShale']

#print(df)

# create a clone of the gr log object and set the template to the vshale template
Vsh_log=gr.clone(parameters['suffix'], copy_values=False,template=Vsh_template[0])

#Assign the MD and Vsh values to the new log
Vsh_log.set_values(df.MD.to_list(), df['vshale'].to_list())

print('written values back to Petrel')