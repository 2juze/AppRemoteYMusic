from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSessionManager
)


async def get_session():
    manager = await GlobalSystemMediaTransportControlsSessionManager.request_async()
    sessions = manager.get_sessions()

    for session in sessions:
        if "yandex" in session.source_app_user_model_id.lower():
            return session

    return None


async def get_track_info():
    session = await get_session()

    if session is None:
        return None

    properties = await session.try_get_media_properties_async()

    return {
        "title": properties.title,
        "artist": properties.artist,
        "album": properties.album_title,
    }


async def play_pause():
    session = await get_session()

    if session is None:
        return "Яндекс Музыка не найдена"

    info = session.get_playback_info()
    status = int(info.playback_status)

    if status == 4:
        await session.try_pause_async()
        return "Пауза"

    await session.try_play_async()
    return "Воспроизведение"


async def next_track():
    session = await get_session()

    if session is None:
        return "Яндекс Музыка не найдена"

    await session.try_skip_next_async()
    return "Следующий трек"


async def previous_track():
    session = await get_session()

    if session is None:
        return "Яндекс Музыка не найдена"

    await session.try_skip_previous_async()
    return "Предыдущий трек"