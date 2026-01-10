document.getElementById("resumeForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  document.getElementById("status").innerText = "Generating resume... ⏳";

  const data = {
    name: name.value,
    email: email.value,
    phone: phone.value,
    address: address.value,
    linkedin: linkedin.value,
    job_role: job_role.value,
    summary: summary.value,
    skills: skills.value,
    education: education.value,
    projects: projects.value,
    achievements: achievements.value,
    certifications: certifications.value,
    template: template.value
  };

  const response = await fetch("http://127.0.0.1:8000/generate-resume", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const blob = await response.blob();
  const url = window.URL.createObjectURL(blob);

  const a = document.createElement("a");
  a.href = url;
  a.download = "resume.pdf";
  a.click();

  document.getElementById("status").innerText = "Resume downloaded ✅";
});