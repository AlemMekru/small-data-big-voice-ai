
import io
import wave
import numpy as np
import pandas as pd
import altair as alt
import streamlit as st


def render_waveform(audio_bytes, audio_id):

    try:
        with wave.open(io.BytesIO(audio_bytes), "rb") as wav:
            sample_rate = wav.getframerate()
            channels = wav.getnchannels()

            if wav.getsampwidth() != 2:
                raise ValueError("16-bit PCM WAV required")

            samples = np.frombuffer(
                wav.readframes(wav.getnframes()),
                dtype="<i2"
            ).astype(np.float32) / 32768

        samples = samples.reshape(-1, channels)

        if len(samples) == 0:
            raise ValueError("Empty recording")

        duration = len(samples) / sample_rate

        block = max(1, int(np.ceil(len(samples) / 2000)))
        indices = np.arange(0, len(samples), block)

        data = pd.DataFrame({
            "time": indices / sample_rate,
            "minimum": np.minimum.reduceat(
                samples.min(axis=1), indices
            ),
            "maximum": np.maximum.reduceat(
                samples.max(axis=1), indices
            )
        })

        peak = max(float(np.abs(samples).max()), 0.001)
        selection = alt.selection_interval(
            name="segment",
            encodings=["x"],
            zoom=False,
            mark=alt.BrushConfig(
                fill="#00E5FF",
                fillOpacity=0.35,
                stroke="#00B8D4",
                strokeWidth=2.5,
                strokeOpacity=1
            )
        )

        chart = (
            alt.Chart(data)
            .mark_rule(strokeWidth=1.5)
            .encode(
                x=alt.X(
                    "time:Q",
                    title="Time (seconds)",
                    scale=alt.Scale(domain=[0, duration])
                ),
                y=alt.Y(
                    "minimum:Q",
                    title="Amplitude",
                    scale=alt.Scale(
                        domain=[-peak * 1.1, peak * 1.1],
                        nice=False
                    )
                ),
                y2="maximum:Q",
                color=alt.condition(
                    selection,
                    alt.value("#00C853"),
                    alt.value("#9333EA"),
                    empty=False
                )
            )
            .add_params(selection)
            .properties(height=280)
        )

        st.caption("Drag across the waveform to select a segment.")

        event = st.altair_chart(
            chart,
            width="stretch",
            theme=None,
            key=f"waveform_{audio_id}",
            on_select="rerun"
        )

        selected = event.selection.get("segment", {})
        bounds = selected.get("time") or selected.get("x")

        if bounds and len(bounds) == 2:
            start, end = sorted(bounds)
            start = max(0.0, start)
            end = min(duration, end)

            if end > start:
                st.success(
                    f"Selected segment: {start:.2f}s – {end:.2f}s"
                )
                return start, end

        return None

    except Exception as error:
        st.warning(f"Waveform unavailable: {error}")
        return None

    
def extract_audio_segment(audio_bytes, start, end):

    with wave.open(io.BytesIO(audio_bytes), "rb") as source:
        sample_rate = source.getframerate()

        start_frame = max(0, int(start * sample_rate))
        end_frame = min(
            source.getnframes(),
            int(end * sample_rate)
        )

        if end_frame <= start_frame:
            raise ValueError("Invalid audio segment")

        source.setpos(start_frame)
        frames = source.readframes(end_frame - start_frame)

        output = io.BytesIO()

        with wave.open(output, "wb") as target:
            target.setparams(source.getparams())
            target.writeframes(frames)

    return output.getvalue()

