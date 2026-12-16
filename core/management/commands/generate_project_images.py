"""Render branded case-study visuals (cover, interface, dashboard) per project.

    python manage.py generate_project_images            # write static/images/projects/*.jpg
    python manage.py generate_project_images --install  # also attach them to existing projects
"""
from django.core.management.base import BaseCommand

from core.models import Project, ProjectImage
from core.project_visuals import VARIANTS, branded_image_file, render_project_image


class Command(BaseCommand):
    help = 'Generate branded getNexiro project mockups and optionally attach them to projects.'

    def add_arguments(self, parser):
        parser.add_argument('--slug', help='Only this project slug')
        parser.add_argument('--install', action='store_true',
                            help='Replace project cover and gallery images in MEDIA_ROOT')

    def handle(self, *args, **opts):
        qs = Project.objects.select_related('category').order_by('order', 'pk')
        if opts.get('slug'):
            qs = qs.filter(slug=opts['slug'])
        for project in qs:
            for variant in VARIANTS:
                path = render_project_image(project, variant)
                self.stdout.write(f'  [OK] {path.relative_to(path.parents[3])}')
            if opts['install']:
                install_project_images(project)
                self.stdout.write(f'  [OK] installed images for {project.slug}')


def install_project_images(project):
    """Attach the committed branded images to a project and its gallery."""
    cover = branded_image_file(project.slug, 'cover')
    if cover:
        project.image.save(cover.name, cover, save=True)
    gallery = list(project.gallery_images.order_by('order', 'pk'))
    for idx, variant in enumerate(('interface', 'dashboard')):
        file = branded_image_file(project.slug, variant)
        if not file:
            continue
        if idx < len(gallery):
            gallery[idx].image.save(file.name, file, save=True)
        else:
            ProjectImage.objects.create(project=project, order=idx + 1, image=file)
