class BiomedicalEngineer:
    """Base class representing a Biomedical Engineer"""
    
    def __init__(self, name, specialization, years_experience, country):
        self._name = name
        self._specialization = specialization
        self._years_experience = years_experience
        self._country = country  # New attribute
        self._projects_completed = 0
        
    def work_on_project(self, project_name):
        print(f"\n{self._name} from {self._country} is working on: {project_name}")
        self._projects_completed += 1
        return f"Project '{project_name}' started"
        
    def get_expertise_level(self):
        if self._years_experience < 3:
            return "Junior Engineer"
        elif self._years_experience < 8:
            return "Mid-level Engineer"
        else:
            return "Senior Engineer"
            
    def display_info(self):
        print(f"\n{'='*40}")
        print(f"👨‍🔬 Biomedical Engineer: {self._name}")
        print(f"🌍 Country: {self._country}")
        print(f"🔬 Specialization: {self._specialization}")
        print(f"📅 Experience: {self._years_experience} years")
        print(f"🏆 Level: {self.get_expertise_level()}")
        print(f"📊 Projects Completed: {self._projects_completed}")


class MedicalDeviceEngineer(BiomedicalEngineer):
    """Specialized class for medical device engineers"""
    
    def __init__(self, name, years_experience, country):
        super().__init__(name, "Medical Devices", years_experience, country)
        self._devices_certified = 0  # Encapsulated
        
    def certify_device(self, device_name):
        print(f"\n{self._name} is certifying: {device_name}")
        self._devices_certified += 1
        return f"🩺 Device '{device_name}' certified (Total: {self._devices_certified})"
        
    def display_info(self):
        super().display_info()
        print(f"💊 Medical Devices Certified: {self._devices_certified}")
        print("="*40)


class TissueEngineeringResearcher(BiomedicalEngineer):
    """Specialized class for tissue engineering researchers"""
    
    def __init__(self, name, years_experience, country):
        super().__init__(name, "Tissue Engineering", years_experience, country)
        self._publications = 0
        self._research_focus = "Regenerative Medicine"  # New attribute
        
    def publish_research(self, paper_title):
        print(f"\n📚 {self._name} published: '{paper_title}'")
        self._publications += 1
        return f"📄 New publication (Total: {self._publications})"
        
    def display_info(self):
        super().display_info()
        print(f"🔍 Research Focus: {self._research_focus}")
        print(f"📑 Publications: {self._publications}")
        print("="*40)


# Demonstration with personalized profiles
if __name__ == "__main__":
    print("\n=== 🌍 Global Biomedical Engineering Team ===")
    
    # Muslim engineer from Egypt
    muhammed = MedicalDeviceEngineer("Muhammed Al-Farsi", 9, "Egypt")
    muhammed.work_on_project("Low-Cost Dialysis Machine")
    muhammed.certify_device("Portable Ultrasound Scanner")
    muhammed.certify_device("Arabic-Enabled ECG Monitor")
    muhammed.display_info()
    
    # Ethiopian engineer
    erziku = BiomedicalEngineer("Erziku Tesfaye", "Prosthetics", 4, "Ethiopia")
    erziku.work_on_project("3D Printed Prosthetic Limbs")
    erziku.work_on_project("Amharic Voice-Controlled Wheelchair")
    erziku.display_info()
    
    # Chinese engineer
    yenus = TissueEngineeringResearcher("Yenus Li", 12, "China")
    yenus.work_on_project("Bamboo-Based Scaffolds for Bone Regrowth")
    yenus.publish_research("Traditional Chinese Medicine in Tissue Engineering")
    yenus.publish_research("Green Tea Extract for Wound Healing")
    yenus.display_info()