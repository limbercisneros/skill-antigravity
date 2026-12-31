# Íconos No Disponibles, Extras Legacy y Alias en Material Symbols Outlined

Al consultar los metadatos oficiales de [Google Fonts Icons](https://fonts.google.com/icons) (`https://fonts.google.com/metadata/icons?key=material_symbols&incomplete=true`) aparecen **4,279 nombres únicos**:

| Grupo | Cantidad | Estado en esta skill |
| :--- | ---: | :--- |
| **Oficiales en Material Symbols Outlined** | **3949** | Descargados al 100 % en `resources/icons/material-symbols-outlined/` (0 errores). |
| **No disponibles (HTTP 404)** | **41** | No existen en Material Symbols Outlined. Documentados abajo con explicación y equivalente. |
| **Extras legacy con glifo único** | **30** | No figuran como oficiales en metadatos, pero el CDN aún sirve un SVG distinto. Guardados aparte en `resources/icons/legacy-extra/`. |
| **Alias legacy exactos** | **259** | El CDN sirve un SVG con ruta **idéntica byte a byte** a un ícono canónico ya descargado. |

> **Nota técnica**: los nombres faltantes provienen de la generación anterior (*Material Icons*). En *Material Symbols*, variantes como `_outline`, `_filled`, `_select` o `_alt` se consolidaron en un único nombre base porque el estilo relleno se controla mediante el eje variable `FILL` (`0` = outline, `1` = relleno).

Volvé a la guía principal en [material-symbols-outlined.md](./material-symbols-outlined.md).

---

## 1. Íconos que NO existen en Material Symbols Outlined (41)

Ninguno de estos 41 nombres existe en los metadatos ni responde en el CDN de *Material Symbols Outlined* (`HTTP 404`).

| Nombre legacy | Equivalente sugerido | Motivo |
| :--- | :--- | :--- |
| `block_flipped` | `block` | Variante invertida obsoleta; Material Symbols conserva únicamente `block`. |
| `catching_pokemon` | `— (sin equivalente directo)` | Ícono de marca/entretenimiento (Pokémon) no migrado a Material Symbols. |
| `discount` | `percent / sell` | No existe `discount` en Material Symbols; usa `percent` o `sell`. |
| `fire_hydrant_alt` | `fire_hydrant` | Variante `_alt` eliminada; usa `fire_hydrant`. |
| `fitbit` | `watch / monitor_heart` | Ícono de marca Fitbit no incluido en Material Symbols; usa `watch` o `monitor_heart`. |
| `info_outline` | `info` | Sufijo `_outline` eliminado; en Material Symbols `info` es outline por defecto (`FILL=0`). |
| `miscellaneous_services` | `build / handyman / settings` | Categoría legacy eliminada; usa `settings`, `build` o `handyman`. |
| `no_cell` | `mobile_off` | Renombrado en Material Symbols a `mobile_off`. |
| `no_meals_ouline` | `no_meals` | Error tipográfico original (`ouline` por `outline`); usa `no_meals`. |
| `panorama_horizontal_select` | `panorama_horizontal` | Sufijo `_select` eliminado; controla el estado relleno con el eje `FILL=1`. |
| `panorama_photosphere_select` | `panorama_photosphere` | Sufijo `_select` eliminado; controla el estado relleno con el eje `FILL=1`. |
| `panorama_vertical_select` | `panorama_vertical` | Sufijo `_select` eliminado; controla el estado relleno con el eje `FILL=1`. |
| `panorama_wide_angle_select` | `panorama_wide_angle` | Sufijo `_select` eliminado; controla el estado relleno con el eje `FILL=1`. |
| `person_add_alt_1` | `person_add` | Variante `_alt_1` consolidada en `person_add`. |
| `person_remove_alt_1` | `person_remove` | Variante `_alt_1` consolidada en `person_remove`. |
| `pix` | `payments / qr_code_2` | Ícono de marca Pix (sistema de pagos) no migrado a Material Symbols; usa `payments` o `qr_code_2`. |
| `play_circle_filled` | `play_circle` | Sufijo `_filled` eliminado; usa `play_circle` (con `FILL=1` si se requiere relleno). |
| `play_circle_outline` | `play_circle` | Sufijo `_outline` eliminado; en Material Symbols `play_circle` es outline por defecto. |
| `signal_cellular_connected_no_internet_1_bar` | `signal_cellular_connected_no_internet_0_bar / signal_cellular_connected_no_internet_4_bar` | Material Symbols eliminó los niveles intermedios (`1_bar`, `2_bar`, `3_bar`); conserva solo los extremos `0_bar` y `4_bar`. |
| `signal_cellular_connected_no_internet_2_bar` | `signal_cellular_connected_no_internet_0_bar / signal_cellular_connected_no_internet_4_bar` | Material Symbols eliminó los niveles intermedios (`1_bar`, `2_bar`, `3_bar`); conserva solo los extremos `0_bar` y `4_bar`. |
| `signal_cellular_connected_no_internet_3_bar` | `signal_cellular_connected_no_internet_0_bar / signal_cellular_connected_no_internet_4_bar` | Material Symbols eliminó los niveles intermedios (`1_bar`, `2_bar`, `3_bar`); conserva solo los extremos `0_bar` y `4_bar`. |
| `signal_wifi_1_bar` | `network_wifi_1_bar / network_wifi_2_bar / network_wifi_3_bar / wifi_1_bar / wifi_2_bar` | Material Symbols reemplazó los niveles intermedios `signal_wifi_1..3_bar` por `network_wifi_*` o `wifi_*`. |
| `signal_wifi_1_bar_lock` | `network_wifi_locked / wifi_lock` | Material Symbols consolidó los niveles intermedios Wi-Fi con candado en `network_wifi_locked` o `wifi_lock`. |
| `signal_wifi_2_bar` | `network_wifi_1_bar / network_wifi_2_bar / network_wifi_3_bar / wifi_1_bar / wifi_2_bar` | Material Symbols reemplazó los niveles intermedios `signal_wifi_1..3_bar` por `network_wifi_*` o `wifi_*`. |
| `signal_wifi_2_bar_lock` | `network_wifi_locked / wifi_lock` | Material Symbols consolidó los niveles intermedios Wi-Fi con candado en `network_wifi_locked` o `wifi_lock`. |
| `signal_wifi_3_bar` | `network_wifi_1_bar / network_wifi_2_bar / network_wifi_3_bar / wifi_1_bar / wifi_2_bar` | Material Symbols reemplazó los niveles intermedios `signal_wifi_1..3_bar` por `network_wifi_*` o `wifi_*`. |
| `signal_wifi_3_bar_lock` | `network_wifi_locked / wifi_lock` | Material Symbols consolidó los niveles intermedios Wi-Fi con candado en `network_wifi_locked` o `wifi_lock`. |
| `signal_wifi_connected_no_internet_0` | `signal_wifi_bad / signal_wifi_off` | Material Symbols reemplazó los niveles numerados `0`–`3` sin internet por `signal_wifi_bad`. |
| `signal_wifi_connected_no_internet_1` | `signal_wifi_bad / signal_wifi_off` | Material Symbols reemplazó los niveles numerados `0`–`3` sin internet por `signal_wifi_bad`. |
| `signal_wifi_connected_no_internet_2` | `signal_wifi_bad / signal_wifi_off` | Material Symbols reemplazó los niveles numerados `0`–`3` sin internet por `signal_wifi_bad`. |
| `signal_wifi_connected_no_internet_3` | `signal_wifi_bad / signal_wifi_off` | Material Symbols reemplazó los niveles numerados `0`–`3` sin internet por `signal_wifi_bad`. |
| `signal_wifi_statusbar_1_bar` | `signal_wifi_statusbar_null / signal_wifi_statusbar_not_connected / wifi` | Material Symbols eliminó niveles intermedios de la barra de estado Wi-Fi (`1_bar`–`3_bar`). |
| `signal_wifi_statusbar_2_bar` | `signal_wifi_statusbar_null / signal_wifi_statusbar_not_connected / wifi` | Material Symbols eliminó niveles intermedios de la barra de estado Wi-Fi (`1_bar`–`3_bar`). |
| `signal_wifi_statusbar_3_bar` | `signal_wifi_statusbar_null / signal_wifi_statusbar_not_connected / wifi` | Material Symbols eliminó niveles intermedios de la barra de estado Wi-Fi (`1_bar`–`3_bar`). |
| `signal_wifi_statusbar_connected_no_internet` | `signal_wifi_statusbar_not_connected / signal_wifi_bad` | Material Symbols simplificó los estados de barra de estado Wi-Fi sin internet. |
| `signal_wifi_statusbar_connected_no_internet_1` | `signal_wifi_statusbar_not_connected / signal_wifi_bad` | Material Symbols simplificó los estados de barra de estado Wi-Fi sin internet. |
| `signal_wifi_statusbar_connected_no_internet_2` | `signal_wifi_statusbar_not_connected / signal_wifi_bad` | Material Symbols simplificó los estados de barra de estado Wi-Fi sin internet. |
| `signal_wifi_statusbar_connected_no_internet_3` | `signal_wifi_statusbar_not_connected / signal_wifi_bad` | Material Symbols simplificó los estados de barra de estado Wi-Fi sin internet. |
| `signal_wifi_statusbar_connected_no_internet_4` | `signal_wifi_statusbar_not_connected / signal_wifi_bad` | Material Symbols simplificó los estados de barra de estado Wi-Fi sin internet. |
| `wb_twighlight` | `wb_twilight` | Error tipográfico original (`twighlight` por `twilight`); usa `wb_twilight`. |
| `workspaces_filled` | `workspaces` | Sufijo `_filled` eliminado; usa `workspaces` (con `FILL=1` si se requiere relleno). |

---

## 2. Íconos legacy-extra con glifo único (30)

No están listados en la familia oficial *Material Symbols Outlined* de `fonts.google.com/icons`, pero `fonts.gstatic.com` todavía entrega un SVG único para ellos. Se descargaron por separado en `resources/icons/legacy-extra/` para evitar perder glifos históricos sin mezclarlos con la colección canónica.

| Nombre legacy | SVG | Equivalente canónico sugerido | Explicación |
| :--- | :--- | :--- | :--- |
| `assistant` | [svg](../../resources/icons/legacy-extra/assistant.svg) | `wand_stars / psychology / star_shine` | Sustituido en Material Symbols por íconos de IA/asistente más específicos. |
| `auto_awesome` | [svg](../../resources/icons/legacy-extra/auto_awesome.svg) | `wand_stars / star_shine` | En Material Symbols Outlined no está listado oficialmente; usa `wand_stars` o `star_shine` para IA/generación. |
| `auto_fix_high` | [svg](../../resources/icons/legacy-extra/auto_fix_high.svg) | `wand_stars / edit_fix_auto` | En Material Symbols se consolidó en `wand_stars` o utilidades de edición. |
| `auto_fix_normal` | [svg](../../resources/icons/legacy-extra/auto_fix_normal.svg) | `wand_stars` | Alias legacy de herramienta mágica con glifo distinto al estándar. |
| `auto_fix_off` | [svg](../../resources/icons/legacy-extra/auto_fix_off.svg) | `wand_stars` | Sin equivalente exacto tachado en catálogo oficial; considerar `block` o estado deshabilitado. |
| `auto_graph` | [svg](../../resources/icons/legacy-extra/auto_graph.svg) | `monitoring / show_chart` | Sustituido por `monitoring` o `show_chart`. |
| `auto_mode` | [svg](../../resources/icons/legacy-extra/auto_mode.svg) | `autorenew / cycle` | Sustituido por `autorenew` o `cycle`. |
| `battery_saver` | [svg](../../resources/icons/legacy-extra/battery_saver.svg) | `battery_plus / energy_savings_leaf` | Sustituido por íconos de ahorro energético o batería actuales. |
| `camera_enhance` | [svg](../../resources/icons/legacy-extra/camera_enhance.svg) | `photo_camera / auto_awesome_mosaic` | Variante legacy de cámara con estrella. |
| `cloudy_snowing` | [svg](../../resources/icons/legacy-extra/cloudy_snowing.svg) | `weather_snowy / snowy` | Reemplazado por nomenclatura meteorológica unificada. |
| `crop_landscape` | [svg](../../resources/icons/legacy-extra/crop_landscape.svg) | `crop_16_9 / rectangle` | Reemplazado por proporciones explícitas de recorte. |
| `do_disturb_alt` | [svg](../../resources/icons/legacy-extra/do_disturb_alt.svg) | `do_not_disturb_on` | Variante legacy alternativa de No molestar. |
| `do_not_disturb` | [svg](../../resources/icons/legacy-extra/do_not_disturb.svg) | `do_not_disturb_on` | En Material Symbols el nombre canónico es `do_not_disturb_on` / `do_not_disturb_off`. |
| `drive_file_rename_outline` | [svg](../../resources/icons/legacy-extra/drive_file_rename_outline.svg) | `edit / border_color` | Renombrado en Material Symbols; usa `edit`. |
| `expand_less` | [svg](../../resources/icons/legacy-extra/expand_less.svg) | `keyboard_arrow_up` | Nombre legacy reemplazado por `keyboard_arrow_up`. |
| `expand_more` | [svg](../../resources/icons/legacy-extra/expand_more.svg) | `keyboard_arrow_down` | Nombre legacy reemplazado por `keyboard_arrow_down`. |
| `face_retouching_natural` | [svg](../../resources/icons/legacy-extra/face_retouching_natural.svg) | `face_retouching_off / face` | Variante legacy de retoque facial. |
| `generating_tokens` | [svg](../../resources/icons/legacy-extra/generating_tokens.svg) | `token / toll` | Variante legacy de tokens/IA. |
| `hourglass_full` | [svg](../../resources/icons/legacy-extra/hourglass_full.svg) | `hourglass / hourglass_bottom` | Consolidado en `hourglass` (FILL=0/1). |
| `image_not_supported` | [svg](../../resources/icons/legacy-extra/image_not_supported.svg) | `hide_image / broken_image` | Reemplazado por `hide_image` o `broken_image`. |
| `insights` | [svg](../../resources/icons/legacy-extra/insights.svg) | `analytics / monitoring` | Consolidado en `analytics` o `monitoring`. |
| `movie_filter` | [svg](../../resources/icons/legacy-extra/movie_filter.svg) | `movie_edit / filter` | Variante legacy de filtro de video. |
| `offline_bolt` | [svg](../../resources/icons/legacy-extra/offline_bolt.svg) | `bolt / offline_pin` | Variante legacy de rayo en círculo. |
| `photo_filter` | [svg](../../resources/icons/legacy-extra/photo_filter.svg) | `filter_vintage / wand_stars` | Variante legacy de filtro fotográfico. |
| `replay_circle_filled` | [svg](../../resources/icons/legacy-extra/replay_circle_filled.svg) | `replay` | Sufijo `_filled` eliminado en Material Symbols (usa `FILL=1` en variable font). |
| `screenshot` | [svg](../../resources/icons/legacy-extra/screenshot.svg) | `screenshot_frame / screenshot_region / screenshot_monitor` | Material Symbols reemplazó `screenshot` por variantes específicas (`screenshot_frame`, `screenshot_region`, `screenshot_monitor`). |
| `settings_suggest` | [svg](../../resources/icons/legacy-extra/settings_suggest.svg) | `settings / tune / wand_stars` | Nombre legacy de ajustes con destellos; usa `settings`, `tune` o `wand_stars` según el contexto. |
| `smart_button` | [svg](../../resources/icons/legacy-extra/smart_button.svg) | `smart_card_reader / touch_app / buttons_alt` | Variante legacy de botón inteligente no listada oficialmente en Material Symbols. |
| `tips_and_updates` | [svg](../../resources/icons/legacy-extra/tips_and_updates.svg) | `lightbulb / lightbulb_2` | Variante legacy de bombilla con destellos; usa `lightbulb` o `lightbulb_2`. |
| `transcribe` | [svg](../../resources/icons/legacy-extra/transcribe.svg) | `speech_to_text / record_voice_over / subtitles` | Renombrado/reemplazado en Material Symbols; usa `speech_to_text`, `record_voice_over` o `subtitles`. |

---

## 3. Alias legacy idénticos a íconos canónicos (259)

Estos nombres de *Material Icons* no aparecen como oficiales en los metadatos de *Material Symbols*, pero al pedir su SVG en el CDN devuelven exactamente el mismo trazo que el ícono canónico indicado. **No hace falta duplicarlos**: usá siempre el nombre canónico.

| Legacy → Canónico | Legacy → Canónico | Legacy → Canónico |
| :--- | :--- | :--- |
| `access_alarm` → `alarm` | `access_alarms` → `alarm` | `access_time` → `schedule` |
| `access_time_filled` → `schedule` | `ad_units` → `mobile_text` | `add_alarm` → `alarm_add` |
| `add_circle_outline` → `add_circle` | `add_ic_call` → `add_call` | `add_to_home_screen` → `mobile_arrow_up_right` |
| `add_to_photos` → `library_add` | `addchart` → `add_chart` | `airplanemode_active` → `flight` |
| `announcement` → `feedback` | `aod` → `mobile_text_2` | `app_blocking` → `mobile_block` |
| `app_settings_alt` → `mobile_gear` | `app_shortcut` → `mobile_share` | `assessment` → `insert_chart` |
| `assistant_photo` → `flag` | `audiotrack` → `music_note` | `backup` → `cloud_upload` |
| `battery_20` → `battery_1_bar` | `battery_30` → `battery_2_bar` | `battery_50` → `battery_3_bar` |
| `battery_60` → `battery_4_bar` | `battery_80` → `battery_5_bar` | `battery_90` → `battery_6_bar` |
| `battery_std` → `battery_full` | `bluetooth_audio` → `bluetooth_searching` | `book_online` → `mobile_ticket` |
| `bookmark_border` → `bookmark` | `brightness_high` → `brightness_7` | `brightness_low` → `brightness_5` |
| `browser_not_supported` → `web_asset_off` | `business` → `domain` | `camera_alt` → `photo_camera` |
| `camera_front` → `mobile_camera_front` | `camera_rear` → `mobile_camera_rear` | `card_giftcard` → `redeem` |
| `charging_station` → `mobile_charge` | `chat_bubble_outline` → `chat_bubble` | `check_circle_outline` → `check_circle` |
| `class` → `book` | `clear` → `close` | `closed_caption_off` → `closed_caption` |
| `cloud_queue` → `cloud` | `collections` → `filter`, `photo_library` | `color_lens` → `palette` |
| `control_point` → `add_circle` | `create` → `edit` | `crop_din` → `crop_square` |
| `crop_original` → `image`, `photo` | `data_saver_off` → `data_usage` | `delete_outline` → `delete` |
| `delivery_dining` → `moped` | `developer_mode` → `mobile_code` | `device_unknown` → `mobile_question` |
| `directions_boat_filled` → `directions_boat` | `directions_bus_filled` → `directions_bus` | `directions_car_filled` → `directions_car` |
| `directions_railway_filled` → `directions_railway` | `directions_subway_filled` → `directions_subway` | `directions_transit` → `directions_subway` |
| `directions_transit_filled` → `directions_subway` | `do_disturb` → `block` | `do_disturb_off` → `do_not_disturb_off` |
| `do_disturb_on` → `do_not_disturb_on` | `do_not_disturb_alt` → `block` | `dock` → `mobile_dock` |
| `done` → `check` | `drive_eta` → `directions_car` | `drive_file_move_outline` → `drive_file_move` |
| `drive_file_move_rtl` → `drive_file_move` | `edgesensor_high` → `mobile_sensor_hi` | `edgesensor_low` → `mobile_sensor_lo` |
| `email` → `mail` | `emoji_emotions` → `mood` | `emoji_events` → `trophy` |
| `error_outline` → `error` | `face_unlock` → `face` | `favorite_border` → `favorite` |
| `feed` → `news` | `file_download` → `download` | `file_download_done` → `download_done` |
| `file_upload` → `upload` | `filter_hdr` → `landscape` | `filter_list_alt` → `filter_alt` |
| `fmd_good` → `location_on` | `free_breakfast` → `local_cafe` | `games` → `gamepad` |
| `get_app` → `download` | `gpp_good` → `verified_user` | `gps_fixed` → `my_location` |
| `gps_not_fixed` → `location_searching` | `gps_off` → `location_disabled` | `grade` → `star` |
| `headset` → `headphones` | `help_outline` → `help` | `highlight_alt` → `ink_selection` |
| `highlight_off` → `cancel` | `home_filled` → `home` | `https` → `lock` |
| `import_export` → `swap_vert` | `insert_chart_outlined` → `insert_chart` | `insert_comment` → `comment` |
| `insert_drive_file` → `draft` | `insert_emoticon` → `mood` | `insert_invitation` → `event` |
| `insert_link` → `link` | `insert_photo` → `image`, `photo` | `install_mobile` → `mobile_arrow_down` |
| `iso` → `exposure` | `join_full` → `join` | `keyboard_voice` → `mic` |
| `label_important_outline` → `label_important` | `laptop` → `computer` | `launch` → `open_in_new` |
| `lens` → `brightness_1`, `circle` | `lightbulb_outline` → `lightbulb` | `local_airport` → `flight` |
| `local_grocery_store` → `shopping_cart` | `local_hotel` → `hotel` | `local_movies` → `theaters` |
| `local_offer` → `sell` | `local_phone` → `call` | `local_play` → `local_activity` |
| `local_printshop` → `print` | `location_pin` → `location_on` | `lock_outline` → `lock` |
| `loop` → `autorenew` | `mail_outline` → `mail` | `maps_home_work` → `home_work` |
| `markunread` → `mail` | `message` → `chat` | `mic_none` → `mic` |
| `mobile_friendly` → `mobile_check` | `mobile_screen_share` → `mobile_share` | `mode` → `edit` |
| `mode_edit` → `edit` | `mode_edit_outline` → `edit` | `mode_standby` → `adjust` |
| `monetization_on` → `paid` | `money_off_csred` → `money_off` | `motion_photos_off` → `hide_source` |
| `motion_photos_pause` → `motion_photos_paused` | `movie_creation` → `movie` | `navigate_before` → `chevron_backward`, `chevron_left` |
| `navigate_next` → `chevron_forward`, `chevron_right` | `new_releases` → `verified` | `nightlight_round` → `nightlight` |
| `nights_stay` → `partly_cloudy_night` | `no_encryption_gmailerrorred` → `no_encryption` | `not_interested` → `block` |
| `note` → `draft` | `notifications_none` → `notifications` | `offline_share` → `mobile_share_stack` |
| `ondemand_video` → `live_tv` | `outlined_flag` → `flag` | `panorama_fish_eye` → `brightness_1`, `circle` |
| `pause_circle_filled` → `pause_circle` | `pause_circle_outline` → `pause_circle` | `payment` → `credit_card` |
| `people` → `group` | `people_alt` → `group` | `people_outline` → `group` |
| `perm_device_information` → `mobile_info` | `perm_identity` → `person` | `person_add_alt` → `person_add` |
| `person_outline` → `person` | `personal_video` → `tv` | `phone` → `call` |
| `phone_android` → `mobile_2` | `phone_iphone` → `mobile_3` | `phonelink` → `devices` |
| `phonelink_erase` → `mobile_cancel` | `phonelink_lock` → `mobile_lock_portrait` | `phonelink_off` → `devices_off` |
| `phonelink_ring` → `mobile_sound` | `phonelink_setup` → `mobile_gear` | `photo_size_select_actual` → `image`, `photo` |
| `pie_chart_outline` → `pie_chart` | `pie_chart_outlined` → `pie_chart` | `place` → `location_on` |
| `plus_one` → `exposure_plus_1` | `poll` → `insert_chart` | `portrait` → `account_box` |
| `push_pin` → `keep` | `query_builder` → `schedule` | `question_answer` → `forum` |
| `queue` → `library_add` | `remove_circle` → `do_not_disturb_on` | `remove_circle_outline` → `do_not_disturb_on` |
| `remove_red_eye` → `visibility` | `report_gmailerrorred` → `report` | `report_problem` → `warning` |
| `restaurant_menu` → `local_dining` | `restore` → `history` | `room` → `location_on` |
| `save_alt` → `download` | `screen_lock_landscape` → `mobile_lock_landscape` | `screen_lock_portrait` → `mobile_lock_portrait` |
| `screen_lock_rotation` → `mobile_rotate_lock` | `screen_rotation` → `mobile_rotate` | `sd_storage` → `sd_card` |
| `security_update` → `mobile_arrow_down` | `security_update_good` → `mobile_check` | `security_update_warning` → `mobile_alert` |
| `send_to_mobile` → `mobile_arrow_right` | `sentiment_satisfied_alt` → `sentiment_satisfied` | `settings_cell` → `mobile_menu` |
| `settings_input_composite` → `settings_input_component` | `shop_2` → `shop_two` | `shortcut` → `forward` |
| `signal_cellular_no_sim` → `no_sim` | `signal_wifi_4_bar_lock` → `wifi_lock` | `signal_wifi_connected_no_internet_4` → `signal_wifi_bad` |
| `signal_wifi_statusbar_4_bar` → `signal_wifi_4_bar` | `sim_card_alert` → `sd_card_alert` | `smart_screen` → `mobile_dots` |
| `smartphone` → `mobile` | `sms_failed` → `feedback` | `source` → `topic` |
| `star_border` → `star` | `star_border_purple500` → `star` | `star_outline` → `star` |
| `star_purple500` → `star` | `stay_current_landscape` → `mobile_landscape` | `stay_current_portrait` → `mobile` |
| `stay_primary_landscape` → `mobile_landscape` | `stay_primary_portrait` → `mobile_alert` | `store_mall_directory` → `store` |
| `system_security_update` → `mobile_arrow_down` | `system_security_update_good` → `mobile_check` | `system_security_update_warning` → `mobile_alert` |
| `system_update` → `mobile_arrow_down` | `tag_faces` → `mood` | `tap_and_play` → `mobile_cast` |
| `terrain` → `landscape` | `textsms` → `sms` | `thumb_down_alt` → `thumb_down` |
| `thumb_down_off_alt` → `thumb_down` | `thumb_up_alt` → `thumb_up` | `thumb_up_off_alt` → `thumb_up` |
| `time_to_leave` → `directions_car` | `try` → `reviews` | `tungsten` → `fluorescent`, `wb_iridescent` |
| `turned_in` → `bookmark` | `turned_in_not` → `bookmark` | `vibration` → `mobile_vibrate` |
| `volume_down_alt` → `volume_down` | `warning_amber` → `warning` | `watch_later` → `schedule` |
| `wb_cloudy` → `cloud` | `wifi_calling_1` → `wifi_calling_bar_3` | `wifi_calling_2` → `wifi_calling_bar_2` |
| `wifi_calling_3` → `wifi_calling_bar_3` | `work_off` → `enterprise_off` | `work_outline` → `work` |
| `workspaces_outline` → `workspaces` |  |  |
