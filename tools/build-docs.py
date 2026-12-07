#!/usr/bin/env python3
"""Generate synchronized readmes, topic FAQ, history and local Wiki sources."""
from pathlib import Path
import json,shutil,re
kit=Path(__file__).resolve().parents[1];docs=kit/'docs';content=json.loads((docs/'content.json').read_text());history=json.loads((kit/'lib/history.json').read_text());labels={'New':'Neu','Improved':'Verbessert','Fixed':'Behoben','Misc':'Sonstiges'};wiki=kit/'wiki';wiki.mkdir(exist_ok=True)
# Derive current catalog documentation in both languages from the approved feed.
# The same source drives counts, localized series names and every membership row.
catalog = json.loads((kit / 'catalog/catalog.json').read_text())
entries = [entry for entry in catalog['plugins'] if entry.get('approved')]
definitions = catalog['series_definitions']
ordered_series = sorted(definitions, key=lambda key: (definitions[key]['order'], key))
def memberships(entry):
 """Return the newest supported membership list for one approved catalog entry."""
 return entry.get('series_memberships_v3', entry.get('series_memberships_v2', entry.get('series_memberships', [])))
for language in ['en', 'de']:
 label = lambda key: definitions[key]['name_de' if language == 'de' else 'name']
 series_table = ('| Series | Plugins |\n|---|---|\n' if language == 'en' else '| Serie | Plugins |\n|---|---|\n')
 series_table += ''.join('| ' + label(key) + ' | ' + str(sum(key in memberships(entry) for entry in entries)) + ' |\n' for key in ordered_series)
 plugin_table = ('| Plugin | Initials | Series |\n|---|---|---|\n' if language == 'en' else '| Plugin | Kürzel | Serien |\n|---|---|---|\n')
 plugin_table += ''.join('| ' + entry['name'] + ' | ' + entry['icon_label'] + ' | ' + ', '.join(label(key) for key in memberships(entry)) + ' |\n' for entry in entries)
 replacements = {'{{catalog_count}}': str(len(entries)), '{{catalog_revision}}': catalog['catalog_revision'], '{{series_count}}': str(len(definitions)), '{{series_table}}': series_table.rstrip(), '{{plugin_series_table}}': plugin_table.rstrip()}
 for page in ['CATALOG', 'SERIES']:
  for token, value in replacements.items():
   content['pages'][page][language]['body'] = content['pages'][page][language]['body'].replace(token, value)

for language in ['en', 'de']:
 for token, value in replacements.items():
  content['intro'][language] = content['intro'][language].replace(token, value)

for lang in ['en','de']:
 suffix=''if lang=='en'else'-de';other='[Deutsch](README-de.md)'if lang=='en'else'[English](README.md)';faqs='\n\n'.join('### '+q['question'][lang]+'\n\n'+q['answer'][lang]for q in content['faq']);changes=''
 for r in history:
  changes+='### '+r['version']+(' · '+r['date']if r['date']else'')+'\n\n'
  for cat in ['New','Improved','Fixed','Misc']:
   for entry in r['changes'].get(cat,[]):changes+='- **'+(cat if lang=='en'else labels[cat])+':** '+entry[lang]+'\n'
  changes+='\n'
 heading=lambda en,de:en if lang=='en'else de
 readme='# deckerweb Plugin Library\n\n'+other+'\n\n![deckerweb Library](assets-github/'+content.get('branding',{}).get('banner_prefix','banner-')+lang+'.png)\n\n## About\n\n'+content['intro'][lang]+'\n\n**'+heading('Version','Version')+':** '+content['version']+' · WordPress ≥ 6.4 · PHP ≥ 8.0\n\n'+heading('[Documentation](docs/INTEGRATION.md) · [FAQ by topic](docs/FAQ.md) · [Security](SECURITY.md)','[Dokumentation](docs/INTEGRATION-de.md) · [Fragen nach Themen](docs/FAQ-de.md) · [Sicherheit](SECURITY-de.md)')+'\n\n'+content.get('readme_showcase',{}).get(lang,'')+'\n\n## '+heading('Contents','Inhalt')+'\n\n- [At a Glance](#at-a-glance)\n- ['+heading('Installation','Einbindung')+'](#installation)\n- ['+heading('Features','Funktionen')+'](#features)\n- ['+heading('For plugin users','Für Plugin-Nutzer')+'](#for-users)\n- ['+heading('For developers','Für Entwickler')+'](#for-developers)\n- [FAQ](#faq)\n- [Changelog](#changelog)\n- ['+heading('Author and scope','Autor und Umfang')+'](#author)\n- ['+heading('Support','Unterstützung')+'](#support)\n\n<a id="at-a-glance"></a>\n## At a Glance\n\n'+heading('- Selected public GitHub releases with local icons and clear requirements.\n- Search, series and status filters, personal sorting and matching result counts.\n- Optional daily online catalog; independent installed-plugin update checks.','- Ausgewählte öffentliche GitHub-Releases mit lokalen Icons und klaren Voraussetzungen.\n- Suche, Serien- und Statusfilter, persönliche Sortierung und passende Trefferzahlen.\n- Optionaler täglicher Online-Katalog; unabhängige Updateprüfungen installierter Plugins.')+'\n\n<a id="installation"></a>\n## '+heading('Installation and first steps','Einbindung und erste Schritte')+'\n\n'+content['integration'][lang]+'\n\n<a id="features"></a>\n## '+heading('Main features','Hauptfunktionen')+'\n\n### '+heading('Discover suitable plugins','Passende Plugins finden')+'\n\n'+heading('Use Plugins → Add New → deckerweb. Combine search, any available series, plugin status and Fits my installation. Each card explains requirements and safe-pause notices; installation and activation remain separate.','Plugins → Plugin hinzufügen → deckerweb öffnen. Suche, verfügbare Serien, Plugin-Status und „Passt zu meiner Installation“ kombinieren. Jede Karte erklärt Voraussetzungen und Pausenhinweise; Installation und Aktivierung bleiben getrennt.')+'\n\n### '+heading('Approved catalog updates','Freigegebene Katalogupdates')+'\n\n'+heading('The public GitHub catalog address is prefilled. Enable online retrieval in Library settings. Discovery is cached for 24 hours. Approved plugin releases can change without replacing Library code. [Catalog guide](docs/CATALOG.md).','Die öffentliche GitHub-Katalogadresse ist vorausgefüllt. Online-Abfragen in den Library-Einstellungen aktivieren. Die Anzeige wird 24 Stunden gespeichert. Freigegebene Plugin-Releases können sich ohne Austausch des Library-Codes ändern. [Kataloganleitung](docs/CATALOG-de.md).')+'\n\n### '+heading('Shared preferences and safe packages','Gemeinsame Einstellungen und sichere Pakete')+'\n\n'+heading('Installed hosts share settings; deactivation preserves data. Fresh release approval, checksums and archive checks guard first installations; installed updates use their normal updater. [Data](docs/DATA.md) · [Updater integration](docs/UPDATER.md).','Installierte Hosts teilen Einstellungen; Deaktivieren erhält Daten. Frische Freigabe, Prüfsummen und Archivprüfung schützen Erstinstallationen; Bestandsupdates verwenden ihren normalen Updater. [Daten](docs/DATA-de.md) · [Updater-Einbindung](docs/UPDATER-de.md).')+'\n\n'+content.get('readme_overview',{}).get(lang,'')+'\n\n'+content.get('readme_audiences',{}).get(lang,'')+'\n\n## FAQ\n\n'+faqs+'\n\n'+heading('[Complete FAQ by topic](docs/FAQ.md).','[Vollständige Fragen nach Themen](docs/FAQ-de.md).')+'\n\n<a id="changelog"></a>\n## '+heading('Changelog','Änderungsverlauf')+'\n\n'+changes+'<a id="author"></a>\n## '+heading('Author and scope','Autor und Umfang')+'\n\n'+heading('Developed and published by David Decker — DECKERWEB. A shared embedded component for direct-distribution plugins, not a standalone WordPress.org plugin.','Entwickelt und herausgegeben von David Decker — DECKERWEB. Gemeinsame eingebettete Komponente für direkt vertriebene Plugins, kein eigenständiges WordPress.org-Plugin.')+'\n\n<a id="support"></a>\n## '+heading('Issues, security and support','Fragen, Sicherheit und Unterstützung')+'\n\n'+heading('Use the embedding host repository for ordinary issues and questions, and its private reporting channel for security details.','Normale Fehler und Fragen im Repository des einbettenden Hosts melden; Sicherheitsdetails über dessen privaten Meldeweg.')+' '+heading('[Security policy](SECURITY.md).','[Sicherheitsrichtlinie](SECURITY-de.md).')+'\n\n[Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb)\n\n## Copyright & License\n\nCopyright © 2026 David Decker — DECKERWEB. GPL-2.0-or-later. '+heading('[License](LICENSE) · [Artwork and provenance](docs/ASSETS.md).','[Lizenz](LICENSE) · [Grafiken und Herkunft](docs/ASSETS-de.md).')+'\n'
 readme=readme.replace('\n\n[Ko-fi]', '\n\n['+heading('Newsletter','Newsletter')+'](https://deckerwebplugins.com/newsletter/?source=deckerweb-plugin-library&platform=github&lang='+lang+')\n\n[Ko-fi]')
 readme=readme.replace(changes, changes.split('### '+history[7]['version'],1)[0]+'[ '+heading('Complete changelog','Vollständiger Änderungsverlauf')+' ](docs/CHANGELOG'+suffix+'.md)\n\n') if len(history)>7 else readme
 if lang=='de':readme=readme.replace('## About\n','## Über die Library\n').replace('## At a Glance\n','## Auf einen Blick\n').replace('[At a Glance]','[Auf einen Blick]').replace('## Copyright & License\n','## Copyright und Lizenzen\n')
 (kit/('README'+suffix+'.md')).write_text(readme)
 (wiki/('README'+suffix+'.md')).write_text(readme)
 full=''
 for topic in content['full_faq']:
  full+='## '+topic[lang]+'\n\n'+'\n\n'.join('### '+q['question'][lang]+'\n\n'+q['answer'][lang]for q in topic['items'])+'\n\n'
 for name,title,body in [('FAQ',heading('FAQ by topic','Fragen nach Themen'),full),('CHANGELOG',heading('Changelog','Änderungsverlauf'),changes)]:
  link=f'[Deutsch]({name}-de.md)'if lang=='en'else f'[English]({name}.md)';(docs/(name+suffix+'.md')).write_text('# '+title+'\n\n'+link+'\n\n'+body.replace('](docs/', '](')+'\n')
 for name,pages in content['pages'].items():
  page=pages[lang];link=f'[Deutsch]({name}-de.md)'if lang=='en'else f'[English]({name}.md)';(docs/(name+suffix+'.md')).write_text('# '+page['title']+'\n\n'+link+'\n\n'+page['body']+'\n')
 for name in ['FAQ','CHANGELOG','INTEGRATION','DATA','CATALOG','UPDATER','SERIES','TESTING','INLINE','OXYGEN','ASSETS','CONVENTIONS','GLOSSARY','VALIDATION','VALIDATION-0.9.0','VALIDATION-1.1.0','VALIDATION-1.2.0','VALIDATION-1.3.0']:
  text=(docs/(name+suffix+'.md')).read_text().replace('../SECURITY','SECURITY');(wiki/(name+suffix+'.md')).write_text(text)
 shutil.copyfile(kit/('SECURITY'+suffix+'.md'),wiki/('SECURITY'+suffix+'.md'))
 (wiki/'assets').mkdir(exist_ok=True);shutil.copyfile(kit/'assets-github'/(content.get('branding',{}).get('banner_prefix','banner-')+lang+'.png'),wiki/'assets'/(content.get('branding',{}).get('banner_prefix','banner-')+lang+'.png'))
 shutil.copyfile(kit/'assets-github'/('banner-'+lang+'.png'),wiki/'assets'/('banner-'+lang+'.png'))
 shutil.copyfile(kit/'assets-github'/('catalog-real-'+lang+'.png'),wiki/'assets'/('catalog-real-'+lang+'.png'))
 (wiki/('Home'+suffix+'.md')).write_text('# deckerweb Plugin Library\n\n'+('[Deutsch](Home-de)'if lang=='en'else'[English](Home)')+'\n\n![Library](assets/'+content.get('branding',{}).get('banner_prefix','banner-')+lang+'.png)\n\n'+content['intro'][lang]+'\n\n'+heading('Small plugins. Practical improvements.','Kleine Plugins. Konkrete Verbesserungen.')+'\n\n'+ '\n'.join('- ['+heading(en,de)+']('+name+suffix+')'for name,en,de in [('README','Overview','Überblick'),('INTEGRATION','Integration','Einbindung'),('SERIES','Plugin series','Plugin-Serien'),('CATALOG','Catalog','Katalog'),('FAQ','FAQ by topic','Fragen nach Themen'),('DATA','Data & privacy','Daten & Datenschutz'),('UPDATER','Updater','Updater'),('CHANGELOG','Changelog','Änderungsverlauf'),('TESTING','Testing','Tests'),('SECURITY','Security','Sicherheit')])+'\n')
(wiki/'_Sidebar.md').write_text('## English\n\n- [Home](Home)\n- [Overview](README)\n- [Integration](INTEGRATION)\n- [Plugin series](SERIES)\n- [Catalog](CATALOG)\n- [FAQ](FAQ)\n- [Data & privacy](DATA)\n- [Updater](UPDATER)\n- [Testing](TESTING)\n- [Changelog](CHANGELOG)\n- [Security](SECURITY)\n\n## Deutsch\n\n- [Startseite](Home-de)\n- [Überblick](README-de)\n- [Integration](INTEGRATION-de)\n- [Plugin-Serien](SERIES-de)\n- [Katalog](CATALOG-de)\n- [FAQ](FAQ-de)\n- [Daten & Datenschutz](DATA-de)\n- [Updater](UPDATER-de)\n- [Tests](TESTING-de)\n- [Änderungsverlauf](CHANGELOG-de)\n- [Sicherheit](SECURITY-de)\n\n')
# An authoring reference only: external installer components remain excluded from WordPress.org.
(kit/'readme.txt').write_text('=== deckerweb Plugin Library ===\nRequires at least: 6.4\nRequires PHP: 8.0\nStable tag: '+content['version']+'\nLicense: GPLv2 or later\nLicense URI: https://www.gnu.org/licenses/gpl-2.0.html\n\n== Description ==\n'+content['intro']['en']+'\n\nEmbedded component for direct distribution only; not a standalone WordPress.org submission.\n\n== Installation ==\nSee README.md and docs/INTEGRATION.md.\n\n== Frequently Asked Questions ==\n'+ '\n\n'.join('= '+q['question']['en']+' =\n'+q['answer']['en']for q in content['faq'])+'\n\n== Changelog ==\n'+changes+'\n')

# Wiki routes omit Markdown suffixes; repository-only files keep explicit links.
repository = 'https://github.com/deckerweb/deckerweb-plugin-library/blob/main/'
for page in wiki.glob('*.md'):
 text = page.read_text()
 def wiki_link(match):
  label, target = match.groups()
  if target.startswith(('https://', '#')):
   return match[0]
  target, separator, fragment = target.partition('#')
  anchor = separator + fragment if separator else ''
  if target.startswith(('assets-github/', '../assets-github/')):
   target = 'https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/assets/' + Path(target).name
  elif target.endswith('.json'):
   target = repository + ('docs/' if not target.startswith(('docs/', 'lib/', 'integration/')) else '') + target
  elif target.startswith(('lib/', 'tools/', 'integration/')) or target == 'LICENSE':
   target = repository + target
  elif target.startswith('assets/'):
   target = 'https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/' + target
  elif target.endswith('.md'):
   name = Path(target).name[:-3]
   target = name if (wiki / (name + '.md')).exists() else repository + ('docs/' if not target.startswith('../') else '') + Path(target).name
  return '[' + label + '](' + target + anchor + ')'
 text = re.sub(r'\[([^\]]*)\]\(([^)]+)\)', wiki_link, text)
 page.write_text(text)
