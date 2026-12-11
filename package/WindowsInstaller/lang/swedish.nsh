/*
FreeCAD Installer Language File
Language: Swedish
*/

!insertmacro LANGFILE_EXT "Swedish"

${LangFileString} TEXT_INSTALL_CURRENTUSER "(Installerad för aktuell användare)"

${LangFileString} TEXT_WELCOME "Denna guide tar dig igenom installationen av $(^NameDA), $\r$\n\
				$\r$\n\
				$_CLICK"

${LangFileString} TEXT_FINISH_WEBSITE "Besök github.com/Talesdaniel0/TD-Tech för de senaste nyheterna, support och tips"

${LangFileString} SecFileAssocTitle "Filassociationer"
${LangFileString} SecDesktopTitle "Skrivbordsikon"

${LangFileString} SecCoreDescription "TD Tech-filerna."
${LangFileString} SecFileAssocDescription "Filer med ändelsen .FCStd kommer att automatiskt öppnas i TD Tech."
${LangFileString} SecDesktopDescription "En TD Tech-ikon på skrivbordet."

${LangFileString} AlreadyInstalled "TD Tech ${APP_SERIES_KEY2} är redan installerad!$\r$\n\
				Vill du ändå installera TD Tech över den nuvarande versionen?"
${LangFileString} NewerInstalled "Du försöker att installera en äldre version av TD Tech än vad du har installerad.$\r$\n\
				  Om du verkligen vill detta måste du avinstallera den befintliga TD Tech $OldVersionNumber innan."

${LangFileString} FinishPageRun "Kör TD Tech"

${LangFileString} UnNotInRegistryLabel "Kan inte hitta TD Tech i registret.$\r$\n\
					Genvägar på skrivbordet och i startmenyn kommer inte att tas bort."
${LangFileString} UnInstallRunning "Du måste stänga TD Tech först!"
${LangFileString} UnNotAdminLabel "Du måste ha administratörsbehörighet för att avinstallera TD Tech!"
${LangFileString} UnReallyRemoveLabel "Är du säker på att du verkligen vill fullständigt ta bort TD Tech och alla dess komponenter?"
${LangFileString} UnFreeCADPreferencesTitle 'TD Tech-användarinställningar'

${LangFileString} SecUnPreferencesDescription 'Raderar TD Tech-konfiguration$\r$\n\
						(katalog $\"$AppPre\username\$\r$\n\
						$AppSuff\$\r$\n\
						${APP_DIR_USERDATA}$\")$\r$\n\
						för dig eller för alla användare (om du är admin).'
${LangFileString} SecUnProgramFilesDescription "Avinstallera TD Tech och alla dess komponenter."
