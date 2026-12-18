import sqlite3

import streamlit as st

from backend import generate_redesign_with_tool, read_chat_messages, save_chat_exchange
import db


st.set_page_config(page_title="PROJECT REIMAGINE", page_icon="🏠", layout="centered")

st.title("PROJECT REIMAGINE")
st.write("Create a practical room redesign with a theme, budget, and saved chat history.")
st.caption("Use the classroom sample for a quick demo.")

def load_classroom_sample():
	st.session_state.theme = "Futuristic"
	st.session_state.budget_min = 500
	st.session_state.budget_max = 2000
	st.session_state.room_description = "A plain rectangular classroom with desks"


st.button("Load classroom innovation-lab sample", on_click=load_classroom_sample)


try:
	db.init_db()
except sqlite3.Error:
	st.error("The chat database is unavailable. Please refresh and try again.")
	st.stop()

if "session_id" not in st.session_state:
	try:
		user_id = db.insert_sample_user()
		st.session_state.session_id = db.create_chat_session(
			user_id=user_id,
			title="Redesign chat",
			theme="Modern",
			budget_min=500,
			budget_max=2000,
		)
	except sqlite3.Error:
		st.error("The chat database is unavailable. Please refresh and try again.")
		st.stop()

with st.form("redesign_form"):
	theme_options = [
		"Modern",
		"Minimalist",
		"Scandinavian",
		"Futuristic",
		"Bohemian",
		"Traditional",
	]
	theme = st.selectbox(
		"Design theme",
		theme_options,
		index=theme_options.index(st.session_state.get("theme", "Modern")),
		key="theme",
	)

	room_description = st.text_area(
		"Room description",
		value=st.session_state.get("room_description", ""),
		placeholder="Example: A rectangular classroom with desks and limited storage",
		key="room_description",
	)

	budget_column, maximum_column = st.columns(2)
	with budget_column:
		budget_min = st.number_input(
			"Minimum budget",
			min_value=0,
			value=st.session_state.get("budget_min", 500),
			step=50,
			key="budget_min",
		)
	with maximum_column:
		budget_max = st.number_input(
			"Maximum budget",
			min_value=0,
			value=st.session_state.get("budget_max", 2000),
			step=50,
			key="budget_max",
		)

	generate_clicked = st.form_submit_button("Generate")

if generate_clicked:
	if not room_description.strip():
		st.error("Enter a room description before generating a plan.")
	elif budget_min > budget_max:
		st.error("Minimum budget must be less than or equal to maximum budget.")
	else:
		prompt = (
			f"Redesign this room: {room_description.strip()} "
			f"Use the {theme} theme with a budget from {budget_min:g} to {budget_max:g}."
		)
		try:
			result = generate_redesign_with_tool(prompt)
			reply = result["answer"]
			sources = result["sources"]
			tool_output = result.get("tool_output")
		except RuntimeError as error:
			reply = str(error)
			sources = []
			tool_output = None
			st.warning("Text-only fallback: the AI service or tool is unavailable.")

		try:
			save_chat_exchange(st.session_state.session_id, prompt, reply)
		except sqlite3.Error:
			st.warning("The reply is shown, but could not be saved to chat history.")
		st.write(reply)
		if tool_output:
			st.subheader("Shopping brief and budget split")
			st.write("Layout: " + "; ".join(tool_output["layout"]))
			st.write("Furniture: " + ", ".join(tool_output["furniture"]))
			st.write("Decorations: " + ", ".join(tool_output["decorations"]))
			st.write("Colours: " + ", ".join(tool_output["colours"]))
			st.table(tool_output["budget_breakdown"])
			st.caption(tool_output["budget_note"])
		if sources:
			st.caption("Sources: " + ", ".join(sources))

st.divider()
st.subheader("Saved chat history")
try:
	messages = read_chat_messages(st.session_state.session_id)
except sqlite3.Error:
	st.warning("Saved chat history is temporarily unavailable.")
	messages = []
if not messages:
	st.caption("No messages saved yet.")
else:
	for message in messages:
		with st.chat_message(message["role"]):
			st.write(message["content"])
