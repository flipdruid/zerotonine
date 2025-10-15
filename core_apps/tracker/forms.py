from django import forms
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ["number", "straight", "ramble", "agent", "status"]

            
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)        
        agent_choices_raw = Entry.objects.values_list("agent", flat=True)
        # Normalize: strip spaces and lowercase
        normalized_agents = set(agent.strip().lower() for agent in agent_choices_raw if agent.strip())
        # Rebuild choices with original casing (optional)
        choices = [(agent.title(), agent.title().lower()) for agent in normalized_agents]

        self.fields["agent"] = forms.ChoiceField(
            choices=choices,
            required=True,
            label="Agent"
        )


            

