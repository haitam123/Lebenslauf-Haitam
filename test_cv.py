import re
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
@pytest.mark.e2e
def test_cv_header_and_contact_details(page: Page):
    """Verifiziert Identität, Rolle und Kontaktdaten von Haitam El Bathaoui."""
    expect(page.get_by_test_id("candidate-name")).to_have_text("Haitam El Bathaoui")
    expect(page.get_by_test_id("candidate-title")).to_contain_text(
        "Software Test Engineer | Test Automation & Quality Engineering"
    )
    expect(page.get_by_test_id("contact-location")).to_contain_text("Ingolstadt, Deutschland")
    expect(page.get_by_test_id("contact-phone")).to_contain_text("0157 30622769")
    expect(page.get_by_test_id("contact-email")).to_contain_text("Elbathaouihaitam10@gmail.com")
    expect(page.get_by_test_id("contact-linkedin")).to_contain_text("linkedin.com/in/haitam-el-bathaoui")
    expect(page.get_by_test_id("contact-license")).to_contain_text("Führerschein B")


@pytest.mark.regression
def test_experience_and_education_sections(page: Page):
    """Prüft Berufserfahrung bei e.solutions GmbH sowie Studium an der FH Kiel."""
    exp_section = page.get_by_test_id("section-experience")
    expect(exp_section).to_be_visible()
    expect(exp_section).to_contain_text("e.solutions GmbH, Ingolstadt")
    expect(exp_section).to_contain_text("Seit 12/2023")
    expect(page.get_by_test_id("experience-bullet")).to_have_count(4)

    edu_section = page.get_by_test_id("section-education")
    expect(edu_section).to_be_visible()
    expect(edu_section).to_contain_text("Bachelor of Engineering: Mechatronik")
    expect(edu_section).to_contain_text("Fachhochschule Kiel")


@pytest.mark.regression
def test_interactive_skills_filtering(page: Page):
    """Testet die interaktiven Kategorie-Filter unter Technische Kompetenzen."""
    skills_section = page.get_by_test_id("section-skills")
    expect(skills_section).to_be_visible()

    page.get_by_test_id("filter-btn-automation").click()
    expect(page.get_by_test_id("skill-card-automation")).to_be_visible()
    expect(page.get_by_test_id("skill-card-devops")).to_be_hidden()

    page.get_by_test_id("filter-btn-all").click()
    expect(page.get_by_test_id("skill-card-devops")).to_be_visible()


@pytest.mark.smoke
def test_projects_certifications_and_languages(page: Page):
    """Validiert Projekte, ISTQB-Zertifizierung und Sprachkenntnisse."""
    expect(page.get_by_test_id("section-projects")).to_contain_text("Multi-Agent Automation Workflow")
    expect(page.get_by_test_id("section-projects")).to_contain_text("Playwright & pytest")
    expect(page.get_by_test_id("section-certifications")).to_contain_text("ISTQB® CTFL")
    expect(page.get_by_test_id("section-languages")).to_contain_text(re.compile(r"Deutsch.*C1"))