from cegalprizm.pythontool import PetrelConnection

# Start: PWR Description

from cegalprizm.pycoderunner import WorkflowDescription, DomainObjectsEnum

# The class WorkflowDescription is used to define the Cegal Prizm workflow. It is assigned to a Python variable called 'pwr_description' 
pwr_description = WorkflowDescription(name="PWR tutorial",
                                      category="Training workflows",
                                      description="Calculate Vsh using different algorithms",
                                      authors="author@company",
                                      version="1.0")

pwr_description.add_object_ref_parameter(name = "well_id", label = "Select well", description = "Select the well", object_type = DomainObjectsEnum.Well)
pwr_description.add_object_ref_parameter(name = "log_id", label = "Gamma ray input log", description = "Gamma ray log used to calculate Vshale", object_type = DomainObjectsEnum.WellContinuousLog, template_type = 'GammaRay', linked_input_name = "well_id")
pwr_description.add_string_parameter(name = 'suffix', label = 'Name for new vshale log', description = 'Add a name for the new vshale logs to be created', default_value = 'vshale_pwr')

# End: PWR Description

# Establish Petrel connection
petrel = PetrelConnection(allow_experimental=True)
print("Connected to {}".format(petrel.get_current_project_name()))

print(parameters)

# Notebook way of getting objects
#well = [i for i in petrel.wells if i.petrel_name == "15/9-F-12"][0]
#gr = [log for log in well.logs if log.petrel_name == 'Gamma'][0]

# Getting objects from user input
well = petrel.get_petrelobjects_by_guids([parameters['well_id']])[0]
gr = petrel.get_petrelobjects_by_guids([parameters['log_id']])[0]

df = gr.as_dataframe()

# Vshale function
def calculate_vshale(df, gr):
    vshale = (gr-gr.min())/(gr.max()-gr.min())
    return vshale


df['vshale'] = calculate_vshale(df, df.Value)
Vsh_template = [el for el in petrel.templates if el.petrel_name == 'VShale']

# create a clone of the gr log object and set the template to the vshale template
Vsh_log=gr.clone(parameters['suffix'], copy_values=False,template=Vsh_template[0])

#Assign the MD and Vsh values to the new log
Vsh_log.set_values(df.MD.to_list(), df['vshale'].to_list())

print('written values back to Petrel')