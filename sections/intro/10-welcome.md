# Welcome To The Course

Welcome, and thank you for joining. This course teaches you to write YAML that means exactly what you intend. You will build mappings and lists, learn how YAML decides whether a value is text, a number or a boolean, hold whole scripts in one value, and reuse blocks instead of copying them. You will run every command yourself on a practice machine, and you will see the real output of each one.

This page tells you who the course is for, what you will be able to do, and how the course works. Read it once before you start. It takes about five minutes.

## Who this course is for

This course is for people who are new to writing YAML by hand. You do not need to be a programmer. The Data Formats course of this track (ATS160) shows what structured data is and how YAML compares with JSON, TOML and INI; this course assumes that you know those basics. You need to know how to open a terminal, move between folders with `cd`, list files with `ls` and print a file with `cat`. A terminal is a window where you type commands as text, and the program that reads them is called a shell. The course explains every other term the first time it appears.

The course is the second part of the YAML & Config Fundamentals track. At the end of the whole track, you can write valid YAML, spot its common traps, check a file with a linter and a schema, and read the configuration files of containers and Kubernetes. This part is the largest of the track, because almost every mistake in a real YAML file is a syntax mistake.

## What you will be able to do

When you finish this course, you will be able to:

- Write nested mappings, lists and lists of mappings with correct indentation.
- Predict the type YAML gives a value, quote values that must stay strings, and explain where YAML 1.1 tools read a value differently.
- Hold multi-line text, such as a shell script, with `|` and `>` and the chomping indicators, and add comments.
- Put several documents in one file with `---`, and reuse a block with anchors, aliases and merge keys.

## Words you will see

A few words come back on almost every page. The course uses the real technical terms, because these are the words you meet in tool output, in the YAML specification and in other people's projects.

- **Mapping:** a set of `key: value` pairs. Other formats call it an object or a dictionary.
- **Sequence:** an ordered list of values. YAML's name for a list.
- **Scalar:** one single value, such as a string, a number, a boolean or null.
- **Parser:** the part of a program that reads YAML text and turns it into data. Two parsers that follow different YAML versions can read the same file differently.
- **Tag:** the type YAML gives a node, such as `!!str` for a string or `!!int` for an integer.

Each module defines the other terms it needs when they first appear.

## The examples

The examples use a few small, made-up services with short names: `probe`, `relay`, `bridge` and `scout`. The people in the examples have made-up names too, such as Nova Reyes and Kai Okafor. The names have no technical meaning. They are just easy to tell apart in a file or in a command.

In a lab, the work folder gets a number at the end, for example `probe-161-010-02-01`, so that each lab has its own folder.

## How the course is laid out

The course has one section with a short introduction and a few modules. Each module covers one topic. A module has four kinds of pages. The landing page lists the goals, what you should know first and the order of the parts. The parts do the real teaching, one idea per part. A graded lab comes right after the part it practises. The summary page closes the module and repeats the key ideas.

Each module comes with a playground. A playground is a private, ungraded practice machine that runs on your computer. It is a small Linux virtual machine (a complete computer simulated by a program on your real computer) with the YAML and JSON tools already installed. You use it to follow the hands-on steps in the parts. Labs run in their own separate machine, so you can try things in the playground without any risk to your lab score.

## How to read a page

Each part reads like a short chapter of a book. It opens with the problem it solves, explains how the format or the tool handles it, and then shows it on the playground. You run each command yourself and compare your output with the output on the page. Allow about 15 minutes per part, including the hands-on steps.

Each part ends with a "Common pitfalls" box. It lists the mistakes people make most often with that topic. Read it carefully, because the labs check exactly these details.

When you reach a lab, try to solve the task on your own first. The task says what you start with, what to do and how you know you are done. The platform checks your work when you submit. Open the solution only when you are done or truly stuck.

Ready? The next page shows you how to set up your machine for the course.
