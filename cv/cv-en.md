<!--
Edit this file and save it (on GitHub: Commit changes). The page https://pamirus.github.io/cv/
and its PDF are then written again from it, in a few minutes.
A line "### Title | on the right" is a job or a project; a line all in *stars* is the small grey text.
The Turkish CV is cv-tr.md: a change goes into both.
-->

# Pamir Fesçioğlu

Electrical and electronics engineer. C++, Qt and QML, Linux. Istanbul, Türkiye.

- pamirfescioglu@gmail.com
- +90 546 465 32 87
- [linkedin.com/in/zekipamir](https://www.linkedin.com/in/zekipamir)
- [github.com/Pamirus](https://github.com/Pamirus)
- [pamirus.github.io](https://pamirus.github.io/)

Engineer with four years of professional C++ and Qt (Widgets and QML). I build multithreaded, networked desktop and embedded software with graphical interfaces, mostly on Linux. I have added features, refactored, written unit tests and worked on CI automation in large C++ code bases, one of them with more than 40 million lines. My master's courses are on image processing, deep learning and digital signal processing. My interests are autonomous platforms, ground control software and payload control; [mini-gcs](https://github.com/Pamirus/mini-gcs), a ground control station prototype in Qt and QML, comes from there.

## Experience

### Electrical and Electronics Engineer (Software Development) | June 2024 – present

*Antsis Elektronik, Kocaeli, Türkiye*

- Develop and maintain desktop software in C++17 with Qt 5 and Qt 6 that controls and monitors field equipment: a shared library and more than ten applications.
- Move the build from qmake to CMake in a code base that supports Qt 5 and Qt 6 side by side, with both builds giving the same output; shorten builds with ccache and lld; convert classes to the PIMPL idiom.
- Device communication over serial port and HID with binary protocols (framing, acknowledgement, retry), fixes for dropped connections and reconnecting, a virtual device used in place of the real hardware, and a firmware update flow.
- A versioned binary file format that keeps field data readable across releases, locked by checksum tests and checked against real job data.
- Live plots of fast data streams with Qwt; back-pressure and timeout fixes in a WebSocket server for remote monitoring over slow links; data transfer with MQTT and REST.
- Qt Test suites run with ctest, data races found with ThreadSanitizer, automated end-to-end tests of the interface written as Gherkin scenarios.
- Windows installers with MSYS2, Linux .deb packages, releases and release notes on GitLab.

*C++17, Qt 5 and 6, CMake, qmake, Qwt, HID, UART, SQLite, MQTT, GitLab CI, Docker, MSYS2*

### Software Engineer | August 2022 – December 2023

*ICterra Information and Communication Technologies, Istanbul*

- Developed the C++ and Qt interface of enterprise VoIP desk phones and their control systems on Linux.
- Object-oriented design, refactoring and unit tests in a C++ code base with more than 40 million lines.
- Software components on top of socket programming for VoIP and SIP.
- Looked after continuous integration with Jenkins and FitNesse, and worked in English with international teams.

*C++11, Qt 4.8, Linux, SIP, Jenkins, Git, FitNesse*

## Projects

### [mini-gcs](https://github.com/Pamirus/mini-gcs) | Qt 6, QML, C++20

Ground control station prototype and a separate UAV simulator that talk over UDP. Artificial horizon and telemetry, mission planning on a map, survey pattern and geofence, flight recording and replay. Binary protocol with CRC16, sequence numbers, acknowledgement and retry, tested with 30% packet loss. Networking in its own thread; Qt Test suites with an integration test over real UDP; CI on GitHub Actions.

### [pixelforge](https://github.com/Pamirus/pixelforge) | C++20, CMake

Command-line photo filters, rewritten from plain C to C++20 in tagged stages (v0 to v12), each measured on the same 4K photo. The last stage removed bottlenecks found through measurements and assembly, and made six filters 2.4 to 9.9 times faster than the version before: brightness 4.5 times with 8-bit arithmetic, blur (radius 2) 7.8 times with running sums, horizontal flip 8.6 times with NEON instructions. In the histogram on six threads, per-thread counters gave a 2.9 times speedup, while atomic counters made it up to 33 times slower. Google Benchmark, vectorization reports and assembly, GoogleTest, address, undefined behaviour and thread sanitizers; CI with GCC on Ubuntu and Clang on macOS.

### [mini-job-scheduler](https://github.com/Pamirus/mini-job-scheduler) | C++14, CMake

Console job scheduler: thread-safe priority queue, worker threads, PIMPL and the Command pattern.

### [flappy-bird](https://github.com/Pamirus/flappy-bird) | Qt 5 Widgets

2D game drawn with QPainter: timer-driven animation and collision detection.

## Skills

- **Languages:** C++ (C++98 to C++20), C, Java, Python (basic)
- **Qt and build:** Qt 5 and 6 (Widgets, QML and Qt Quick, model/view, Qt Test), Qwt, CMake, qmake, ccache, lld
- **Systems:** Linux (Ubuntu, Debian), POSIX, multithreading, sockets, serial port and HID devices, software for both Windows and Linux
- **Networking:** UDP and TCP, binary protocol design (framing, CRC, acknowledgement and retry), WebSocket, MQTT, REST, SIP and VoIP
- **Design:** Object-oriented design, design patterns and idioms (Command, Observer, PIMPL), data structures and algorithms
- **Testing:** Qt Test, GoogleTest, ctest, FitNesse, Gherkin end-to-end tests, ThreadSanitizer, AddressSanitizer, clang-tidy
- **Tools:** Git, GitLab CI, GitHub Actions, Jenkins, Gerrit, Docker, MSYS2, .deb packaging, SQLite, Jira, Confluence, Doxygen, PlantUML
- **Image processing:** OpenCV, image processing, pattern recognition, machine learning (in graduate courses)

## Education

### MSc, Electronics Engineering | 2026 – present

*Gebze Technical University*

**Completed courses**

- CSE655 Deep Learning and Applications
- ELEC562 Statistical Signal Processing
- ELEC769 Pattern Recognition
- ELM567 Digital Signal Processing
- ELM568 Image Processing
- ELM591 Seminar I
- FBE501 Scientific Research Techniques and Publication Ethics

**Fall 2026**

- ELEC642 Machine Learning for Signal Processing
- ELM657 Advanced C++ for Applied Sciences I
- ELM599 Specialization Course

### BSc, Electrical and Electronics Engineering | 2018 – 2022

*Zonguldak Bülent Ecevit University*

## Languages

Turkish (native), English (advanced, B2 to C1: technical documentation, written and spoken work with international teams)
