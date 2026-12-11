/*
FreeCAD Installer Language File
Language: German
Author: Uwe Stöhr
*/

!insertmacro LANGFILE_EXT "German"

${LangFileString} TEXT_INSTALL_CURRENTUSER "(Installiert für den aktuellen Benutzer)"

${LangFileString} TEXT_WELCOME "Dieser Assistent wird Sie durch die Installation von $(^NameDA) begleiten.$\r$\n\
				$\r$\n\
				$_CLICK"

${LangFileString} TEXT_FINISH_WEBSITE "Besuchen Sie github.com/Talesdaniel0/TD-Tech für aktuelle Neuigkeiten"

${LangFileString} SecFileAssocTitle "Dateizuordnungen"
${LangFileString} SecDesktopTitle "Desktopsymbol"

${LangFileString} SecCoreDescription "Das Programm TD Tech."
${LangFileString} SecFileAssocDescription "Vernüpfung zwischen TD Tech und der .FCStd Dateiendung."
${LangFileString} SecDesktopDescription "Verknüpfung zu TD Tech auf dem Desktop."

${LangFileString} AlreadyInstalled "TD Tech ${APP_SERIES_KEY2} ist bereits installiert!$\r$\n\
				Wollen Sie TD Tech dennoch über die bestehende Version installieren?"
${LangFileString} NewerInstalled "Sie versuchen eine Vesion von TD Tech zu installieren, die älter als die derzeit installierte ist.$\r$\n\
				  Wenn Sie das wirklich wollen, müssen Sie erst das existierende TD Tech $OldVersionNumber deinstallieren."

${LangFileString} FinishPageRun "TD Tech starten"

${LangFileString} UnNotInRegistryLabel "Kann TD Tech nicht in der Registry finden.$\r$\n\
					Desktopsymbole und Einträge im Startmenü können nicht entfernt werden."
${LangFileString} UnInstallRunning "Sie müssen TD Tech zuerst beenden!"
${LangFileString} UnNotAdminLabel "Sie benötigen Administratorrechte um TD Tech zu deinstallieren!"
${LangFileString} UnReallyRemoveLabel "Sind Sie sicher, dass sie TD Tech und all seine Komponenten deinstallieren möchten?"
${LangFileString} UnFreeCADPreferencesTitle 'TD Techs Benutzereinstellungen'

${LangFileString} SecUnPreferencesDescription 'Löscht TD Techs Benutzereinstellungen$\r$\n\
						(Ordner $\"$AppPre\username\$\r$\n\
						$AppSuff\$\r$\n\
						${APP_DIR_USERDATA}$\")$\r$\n\
						für Sie oder für alle Benutzer (wenn Sie Admin sind).'
${LangFileString} DialogUnPreferences 'Sie haben ausgewählt, die TD Tech-Benutzereinstellungen zu löschen.$\r$\n\
						Dies wird auch alle installierten TD Tech-Addons löschen.$\r$\n\
						Sind Sie damit einverstanden?'
${LangFileString} SecUnProgramFilesDescription "Deinstalliert TD Tech und all seine Komponenten."
