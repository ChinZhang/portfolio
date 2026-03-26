from django.core.management.base import BaseCommand
from experience.models import Experience
from project.models import Project
import re


class Command(BaseCommand):
    help = 'Strip <p> and </p> tags from all text fields in the database'

    def handle(self, *args, **options):
        # Strip from experiences
        for exp in Experience.objects.all():
            changed = False
            for field in ['description']:
                val = getattr(exp, field)
                cleaned = re.sub(r'</?p>', '', val)
                if cleaned != val:
                    setattr(exp, field, cleaned)
                    changed = True
            if changed:
                exp.save()
                self.stdout.write(self.style.SUCCESS(f'  Cleaned experience: {exp.title}'))

        # Strip from projects
        for proj in Project.objects.all():
            changed = False
            for field in ['description', 'experience', 'reflection', 'improvements']:
                val = getattr(proj, field)
                cleaned = re.sub(r'</?p>', '', val)
                if cleaned != val:
                    setattr(proj, field, cleaned)
                    changed = True
            if changed:
                proj.save()
                self.stdout.write(self.style.SUCCESS(f'  Cleaned project: {proj.title}'))

        self.stdout.write(self.style.SUCCESS('Done stripping tags.'))
