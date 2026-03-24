import re

def main():
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Nav Links Replacement
        old_nav = """      <div class="nav-links">
        <a href="#home" class="nav-item active">Home</a>
        <a href="#skills" class="nav-item">Services</a>
        <a href="#experience" class="nav-item">About me</a>
        <a href="#projects" class="nav-item">Portfolio</a>
        <a href="#certifications" class="nav-item">Certificates</a>
        <a href="#contact" class="nav-item">Contact me</a>
      </div>"""
        
        new_nav = """      <div class="nav-links">
        <a href="#home" class="nav-item active">Home</a>
        <a href="#skills" class="nav-item">Skills</a>
        <a href="#internships" class="nav-item">Internships</a>
        <a href="#projects" class="nav-item">Projects</a>
        <a href="#training" class="nav-item">Training</a>
        <a href="#certifications" class="nav-item">Certs</a>
        <a href="#experience" class="nav-item">Experience</a>
        <a href="#education" class="nav-item">Education</a>
      </div>"""
        
        content = content.replace(old_nav, new_nav)

        # Extract blocks
        projects_start = content.find('    <!-- PROJECTS -->')
        exp_start = content.find('    <!-- EXPERIENCE -->')
        edu_start = content.find('    <!-- EDUCATION -->')
        certs_start = content.find('    <!-- CERTIFICATIONS -->')
        contact_start = content.find('    <!-- CONTACT -->')

        if -1 in [projects_start, exp_start, edu_start, certs_start, contact_start]:
            print("Failed to find one of the section markers!")
            return

        head = content[:projects_start]
        projects_html = content[projects_start:exp_start]
        exp_html = content[exp_start:edu_start]
        edu_html = content[edu_start:certs_start]
        certs_html = content[certs_start:contact_start]
        tail = content[contact_start:]

        # Split EXPERIENCE into INTERNSHIPS and EXPERIENCE
        # We find the Mentor Me div inside exp_html
        mentor_me_start = exp_html.find('        <div class="exp-item fade-up">\n          <div class="exp-date">Sep 2024 – Nov 2024</div>')
        if mentor_me_start == -1:
            print("Failed to find Mentor Me block")
            return
            
        exp_part1 = exp_html[:mentor_me_start] # up to the end of Metaverse exp
        # close the div and section for the first experience block
        exp_part1 += '      </div>\n    </section>\n\n    <div class="divider"></div>\n\n'

        # Now for Internships (Mentor Me)
        mentor_me_html = exp_html[mentor_me_start:] 
        # replace the title of this section
        internships_html = '''    <!-- INTERNSHIPS -->
    <section id="internships" class="content-section">
      <div class="section-label">Early professional steps</div>
      <h2 class="section-title">Internships</h2>

      <div style="margin-top:2.5rem">
''' + mentor_me_html

        experience_html = exp_part1

        # Split EDUCATION into TRAINING and EDUCATION
        w3_start = edu_html.find('        <div class="edu-card fade-up">\n          <div class="edu-header">\n            <div class="edu-icon">📜</div>')
        if w3_start == -1:
            print("Failed to find W3Grade block")
            return

        edu_part1 = edu_html[:w3_start]
        edu_part1 += '      </div>\n    </section>\n\n    <div class="divider"></div>\n\n'
        
        w3_html = edu_html[w3_start:]
        training_html = '''    <!-- TRAINING -->
    <section id="training" class="content-section">
      <div class="section-label">Upskilling</div>
      <h2 class="section-title">Training</h2>

      <div class="edu-grid">
''' + w3_html

        education_html = edu_part1

        # Reassemble mathematically
        # Skills -> Internship -> Projects -> Training -> Certifications -> Experience -> Education -> Contact
        
        reassembled = head + internships_html + projects_html + training_html + certs_html + experience_html + education_html + tail
        
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(reassembled)
            
        print("Success!")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
