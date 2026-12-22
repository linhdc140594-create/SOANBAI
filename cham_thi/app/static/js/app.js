/**
 * CHAMTHI Pro - Desktop App Client Logic
 * Modern Vanilla JS, Real-time WebSockets & Interactive UI
 */

document.addEventListener('DOMContentLoaded', () => {
  // Global State
  const AppState = {
    sessions: [],
    currentSession: null,
    currentScan: null,
    students: [],
    roster: [],
    editingStudentKey: null,
    ws: null,
    totalSteps: 0,
    currentStep: 0
  };

  // DOM Elements
  const el = {
    // Status badges
    dotLatex: document.getElementById('dot-latex'),
    textLatex: document.getElementById('text-latex'),
    dotAi: document.getElementById('dot-ai'),
    textAi: document.getElementById('text-ai'),
    btnRefreshAll: document.getElementById('btn-refresh-all'),

    // Session controls
    selectSession: document.getElementById('select-session'),
    selectScan: document.getElementById('select-scan'),
    btnLoadSession: document.getElementById('btn-load-session'),

    // Banner summary
    badgeSessionTitle: document.getElementById('badge-session-title'),
    labelActiveScan: document.getElementById('label-active-scan'),
    statTotalStudents: document.getElementById('stat-total-students'),
    statMaxScore: document.getElementById('stat-max-score'),
    statAvgScore: document.getElementById('stat-avg-score'),

    // Action buttons
    btnStartFull: document.getElementById('btn-start-full'),
    btnReapplyAll: document.getElementById('btn-reapply-all'),
    btnOpenFolder: document.getElementById('btn-open-folder'),

    // Progress & Logs
    progressBox: document.getElementById('progress-box'),
    progressStatusText: document.getElementById('progress-status-text'),
    progressPercentLabel: document.getElementById('progress-percent-label'),
    progressFillBar: document.getElementById('progress-fill-bar'),
    liveLog: document.getElementById('live-log'),

    // Table & Search
    inputSearch: document.getElementById('input-search'),
    studentTbody: document.getElementById('student-tbody'),
    countBadge: document.getElementById('count-badge'),

    // PDF Modal
    pdfModal: document.getElementById('pdf-modal'),
    btnCloseModal: document.getElementById('btn-close-modal'),
    modalPdfFrame: document.getElementById('modal-pdf-frame'),
    modalStudentTitle: document.getElementById('modal-student-title'),
    modalScoreBadge: document.getElementById('modal-score-badge'),
    modalEditName: document.getElementById('modal-edit-name'),
    modalEditMade: document.getElementById('modal-edit-made'),
    modalCommentText: document.getElementById('modal-comment-text'),
    modalMcqSummary: document.getElementById('modal-mcq-summary'),
    btnSaveSingleStudent: document.getElementById('btn-save-single-student'),

    // Edit Name Modal
    editNameModal: document.getElementById('edit-name-modal'),
    btnCloseEditModal: document.getElementById('btn-close-edit-modal'),
    btnCancelEdit: document.getElementById('btn-cancel-edit'),
    editSelectRoster: document.getElementById('edit-select-roster'),
    editInputManual: document.getElementById('edit-input-manual'),
    btnConfirmEdit: document.getElementById('btn-confirm-edit')
  };

  // ----------------- 1. INITIALIZATION & SYSTEM STATUS -----------------

  async function checkSystemStatus() {
    try {
      const res = await fetch('/api/status');
      const data = await res.json();

      if (data.has_latex) {
        el.dotLatex.className = 'status-dot active';
        el.textLatex.textContent = 'XeLaTeX: SẴN SÀNG';
      } else {
        el.dotLatex.className = 'status-dot warning';
        el.textLatex.textContent = 'XeLaTeX: CHƯA CÀI (Dùng PyMuPDF)';
      }

      if (data.has_apivn || data.has_gemini) {
        el.dotAi.className = 'status-dot active';
        el.textAi.textContent = `AI: ${data.default_model || 'SẴN SÀNG'}`;
      } else {
        el.dotAi.className = 'status-dot warning';
        el.textAi.textContent = 'AI: Chưa cấu hình Key';
      }
    } catch (err) {
      console.error('Lỗi kiểm tra hệ thống:', err);
    }
  }

  // ----------------- 2. LOAD SESSIONS TREE -----------------

  async function loadSessions() {
    try {
      const res = await fetch('/api/sessions');
      const data = await res.json();
      AppState.sessions = data.sessions || [];

      el.selectSession.innerHTML = '<option value="">-- Chọn buổi thi cần làm việc --</option>';
      AppState.sessions.forEach((s, idx) => {
        const opt = document.createElement('option');
        opt.value = idx;
        const lopFormatted = s.lop_name.replace('LOP_', 'Khối ');
        const tuanFormatted = s.tuan_name.replace('Tuan_', 'Tuần ');
        const buoiFormatted = s.buoi_name.replace('Buoi_', 'Buổi ');
        opt.textContent = `[${lopFormatted}] ${tuanFormatted} - ${buoiFormatted} (${s.scan_files.length} file scan)`;
        el.selectSession.appendChild(opt);
      });

      // Mặc định chọn buổi gần nhất có bài
      if (AppState.sessions.length > 0) {
        el.selectSession.selectedIndex = 1;
        onSessionChanged();
      }
    } catch (err) {
      console.error('Lỗi tải danh sách buổi thi:', err);
    }
  }

  function onSessionChanged() {
    const idx = el.selectSession.value;
    if (idx === '') {
      el.selectScan.innerHTML = '<option value="">Chọn file scan...</option>';
      return;
    }

    const session = AppState.sessions[parseInt(idx)];
    AppState.currentSession = session;

    el.selectScan.innerHTML = '';
    session.scan_files.forEach((f) => {
      const opt = document.createElement('option');
      opt.value = f;
      opt.textContent = f;
      el.selectScan.appendChild(opt);
    });

    if (session.scan_files.length > 0) {
      AppState.currentScan = session.scan_files[0];
      loadSessionData();
    }
  }

  // ----------------- 3. LOAD SESSION DATA & STUDENTS TABLE -----------------

  async function loadSessionData() {
    if (!AppState.currentSession || !el.selectScan.value) return;

    const buoiRel = AppState.currentSession.buoi_dir;
    const scanFile = el.selectScan.value;
    AppState.currentScan = scanFile;

    // Cập nhật banner
    const lopFormatted = AppState.currentSession.lop_name.replace('LOP_', 'Khối ');
    const tuanFormatted = AppState.currentSession.tuan_name.replace('Tuan_', 'Tuần ');
    const buoiFormatted = AppState.currentSession.buoi_name.replace('Buoi_', 'Buổi ');
    el.badgeSessionTitle.textContent = `${lopFormatted} • ${tuanFormatted} • ${buoiFormatted}`;
    el.labelActiveScan.textContent = `Tập tin scan: ${scanFile}`;

    try {
      el.studentTbody.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--text-dim); padding: 40px;">Đang tải dữ liệu bài thi...</td></tr>`;

      const res = await fetch(`/api/session_data?buoi=${encodeURIComponent(buoiRel)}&scan=${encodeURIComponent(scanFile)}`);
      const data = await res.json();

      AppState.students = data.students || [];
      AppState.roster = data.roster || [];

      // Cập nhật danh sách chọn lớp
      populateRosterDropdown(AppState.roster);

      // Thống kê nhanh
      renderSummaryStats(AppState.students);

      // Hiển thị bảng học sinh
      renderStudentsTable(AppState.students);
    } catch (err) {
      console.error('Lỗi nạp dữ liệu buổi thi:', err);
      el.studentTbody.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--accent-rose); padding: 40px;">Không thể tải dữ liệu kết quả bài thi.</td></tr>`;
    }
  }

  function populateRosterDropdown(roster) {
    el.editSelectRoster.innerHTML = '<option value="">-- Chọn học sinh từ danh sách chuẩn --</option>';
    roster.forEach((name) => {
      const opt = document.createElement('option');
      opt.value = name;
      opt.textContent = name;
      el.editSelectRoster.appendChild(opt);
    });
  }

  function renderSummaryStats(students) {
    const total = students.length;
    el.statTotalStudents.textContent = total;
    el.countBadge.textContent = `${total} học sinh`;

    if (total === 0) {
      el.statMaxScore.textContent = '--';
      el.statAvgScore.textContent = '--';
      return;
    }

    const scores = students.map((s) => parseFloat(s.tong_diem || 0));
    const maxScore = Math.max(...scores);
    const avgScore = (scores.reduce((a, b) => a + b, 0) / total).toFixed(2);

    el.statMaxScore.textContent = maxScore.toString();
    el.statAvgScore.textContent = avgScore.toString();
  }

  function renderStudentsTable(students) {
    if (students.length === 0) {
      el.studentTbody.innerHTML = `
        <tr>
          <td colspan="6" style="text-align: center; color: var(--text-dim); padding: 50px 20px;">
            <p style="font-size: 15px; margin-bottom: 8px;">Chưa có kết quả chấm cho file scan này.</p>
            <p style="font-size: 13px;">Bấm nút <strong>"CHẤM TỰ ĐỘNG 1-CHẠM"</strong> ở góc phải để bắt đầu chấm ngay.</p>
          </td>
        </tr>`;
      return;
    }

    el.studentTbody.innerHTML = '';
    students.forEach((s, idx) => {
      const tr = document.createElement('tr');
      const score = parseFloat(s.tong_diem || 0);

      // Phân loại màu điểm
      let scoreClass = 'score-med';
      if (score >= 8.5) scoreClass = 'score-high';
      else if (score >= 6.5) scoreClass = 'score-med';
      else if (score >= 5.0) scoreClass = 'score-low';
      else scoreClass = 'score-bad';

      const sName = s.ho_va_ten_chuan || s.ho_va_ten || `Học sinh ${idx + 1}`;
      const sComment = s.loi_phe || 'Không có nhận xét';

      tr.innerHTML = `
        <td style="text-align: center; font-weight: 700; color: var(--text-dim);">${idx + 1}</td>
        <td>
          <div class="name-editable-cell">
            <span class="student-name-text">${escapeHtml(sName)}</span>
            <button class="edit-pencil-btn" data-key="${s.key}" title="Đổi tên học sinh">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
            </button>
          </div>
        </td>
        <td style="text-align: center; font-weight: 600; color: #cbd5e1;">${s.ma_de || '--'}</td>
        <td style="text-align: center;">
          <span class="score-pill ${scoreClass}">${score}</span>
        </td>
        <td style="color: var(--text-muted); font-size: 13px; max-width: 420px; line-height: 1.4;">
          ${escapeHtml(sComment)}
        </td>
        <td style="text-align: center;">
          <div style="display: flex; gap: 8px; justify-content: center;">
            <button class="btn btn-secondary btn-icon btn-view-pdf" data-key="${s.key}" title="Xem bài chấm và chi tiết">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
              Xem PDF
            </button>
          </div>
        </td>
      `;

      // Event listener cho nút sửa tên
      tr.querySelector('.edit-pencil-btn').addEventListener('click', (e) => {
        e.stopPropagation();
        openEditNameModal(s);
      });

      // Event listener cho nút xem PDF
      tr.querySelector('.btn-view-pdf').addEventListener('click', (e) => {
        e.stopPropagation();
        openPdfModal(s);
      });

      // Click vào row cũng mở modal xem
      tr.style.cursor = 'pointer';
      tr.addEventListener('click', () => openPdfModal(s));

      el.studentTbody.appendChild(tr);
    });
  }

  // ----------------- 4. INLINE EDIT & NAME CORRECTION -----------------

  function openEditNameModal(student) {
    AppState.editingStudentKey = student.key;
    const currentName = student.ho_va_ten_chuan || student.ho_va_ten;
    el.editInputManual.value = currentName;

    // Tự động chọn nếu có trong roster
    let found = false;
    for (let i = 0; i < el.editSelectRoster.options.length; i++) {
      if (el.editSelectRoster.options[i].value.toLowerCase() === currentName.toLowerCase()) {
        el.editSelectRoster.selectedIndex = i;
        found = true;
        break;
      }
    }
    if (!found) el.editSelectRoster.selectedIndex = 0;

    el.editNameModal.style.display = 'flex';
  }

  el.editSelectRoster.addEventListener('change', () => {
    if (el.editSelectRoster.value) {
      el.editInputManual.value = el.editSelectRoster.value;
    }
  });

  async function submitNameCorrection() {
    const key = AppState.editingStudentKey;
    const newName = el.editInputManual.value.trim();

    if (!key || !newName) {
      alert('Vui lòng nhập họ và tên học sinh.');
      return;
    }

    el.btnConfirmEdit.disabled = true;
    el.btnConfirmEdit.textContent = 'Đang dập lại XeLaTeX...';

    try {
      const buoiRel = AppState.currentSession.buoi_dir;
      const scanBase = AppState.currentScan.replace('.pdf', '');

      const res = await fetch('/api/update_student', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          buoi: buoiRel,
          scan: scanBase,
          key: key,
          ho_va_ten: newName
        })
      });

      const resData = await res.json();
      if (res.ok) {
        el.editNameModal.style.display = 'none';
        // Tải lại bảng để cập nhật file PDF mới
        await loadSessionData();
      } else {
        alert('Lỗi cập nhật: ' + (resData.error || 'Không xác định'));
      }
    } catch (err) {
      alert('Lỗi mạng khi cập nhật: ' + err.message);
    } finally {
      el.btnConfirmEdit.disabled = false;
      el.btnConfirmEdit.innerHTML = `<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg> Xác nhận & Dập lại`;
    }
  }

  // ----------------- 5. SIDE-BY-SIDE PDF MODAL -----------------

  function openPdfModal(student) {
    AppState.editingStudentKey = student.key;
    const sName = student.ho_va_ten_chuan || student.ho_va_ten || `Học sinh ${student.key}`;
    const score = parseFloat(student.tong_diem || 0);

    el.modalStudentTitle.textContent = `${sName} (Mã đề: ${student.ma_de || '--'})`;
    el.modalScoreBadge.textContent = `${score} điểm`;

    let scoreClass = 'score-med';
    if (score >= 8.5) scoreClass = 'score-high';
    else if (score >= 6.5) scoreClass = 'score-med';
    else if (score >= 5.0) scoreClass = 'score-low';
    else scoreClass = 'score-bad';
    el.modalScoreBadge.className = `score-pill ${scoreClass}`;

    el.modalEditName.value = sName;
    el.modalEditMade.value = student.ma_de || '';
    el.modalCommentText.textContent = student.loi_phe || 'Không có nhận xét sư phạm';

    // Trắc nghiệm badges
    el.modalMcqSummary.innerHTML = '';
    const mcqObj = student.trac_nghiem?.dap_an || {};
    Object.keys(mcqObj).forEach((qKey) => {
      const badge = document.createElement('span');
      badge.className = 'status-badge';
      badge.style.padding = '3px 8px';
      badge.style.fontSize = '11.5px';
      badge.textContent = `C${qKey}: ${mcqObj[qKey]}`;
      el.modalMcqSummary.appendChild(badge);
    });

    // Nạp PDF vào iframe
    if (student.pdf_rel_path) {
      el.modalPdfFrame.src = student.pdf_rel_path;
    } else {
      el.modalPdfFrame.src = 'about:blank';
    }

    el.pdfModal.style.display = 'flex';
  }

  async function submitModalUpdate() {
    const key = AppState.editingStudentKey;
    const newName = el.modalEditName.value.trim();
    const newMade = el.modalEditMade.value.trim();

    if (!key || !newName) return;

    el.btnSaveSingleStudent.disabled = true;
    el.btnSaveSingleStudent.textContent = 'Đang dập lại XeLaTeX...';

    try {
      const buoiRel = AppState.currentSession.buoi_dir;
      const scanBase = AppState.currentScan.replace('.pdf', '');

      const res = await fetch('/api/update_student', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          buoi: buoiRel,
          scan: scanBase,
          key: key,
          ho_va_ten: newName,
          ma_de: newMade
        })
      });

      if (res.ok) {
        await loadSessionData();
        // Cập nhật lại iframe
        const updatedStudent = AppState.students.find((s) => s.key === key);
        if (updatedStudent && updatedStudent.pdf_rel_path) {
          el.modalPdfFrame.src = updatedStudent.pdf_rel_path + '&t=' + Date.now();
        }
      }
    } catch (err) {
      alert('Lỗi cập nhật: ' + err.message);
    } finally {
      el.btnSaveSingleStudent.disabled = false;
      el.btnSaveSingleStudent.innerHTML = `<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/></svg> Cập nhật & Dập lại XeLaTeX`;
    }
  }

  // ----------------- 6. REAL-TIME WEBSOCKET & GRADING PIPELINE -----------------

  function initWebSocket() {
    const proto = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${proto}//${window.location.host}/ws`;
    AppState.ws = new WebSocket(wsUrl);

    AppState.ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data);
        handleWsMessage(msg);
      } catch (e) {}
    };

    AppState.ws.onclose = () => {
      setTimeout(initWebSocket, 2000);
    };
  }

  function handleWsMessage(msg) {
    if (msg.type === 'log') {
      appendLog(msg.data);
    } else if (msg.type === 'status') {
      if (msg.data.state === 'running') {
        el.progressBox.style.display = 'flex';
        setGradingState(true);
      } else if (msg.data.state === 'completed' || msg.data.state === 'error') {
        setGradingState(false);
        loadSessionData();
      }
    } else if (msg.type === 'progress_step') {
      incrementProgress(msg.data);
    }
  }

  function setGradingState(isRunning) {
    el.btnStartFull.disabled = isRunning;
    el.btnReapplyAll.disabled = isRunning;
    if (isRunning) {
      el.btnStartFull.innerHTML = `<svg class="animate-spin" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10" stroke-opacity="0.25"/><path d="M12 2a10 10 0 0 1 10 10"/></svg> ĐANG CHẤM BÀI...`;
      AppState.currentStep = 0;
      el.progressFillBar.style.width = '10%';
      el.progressPercentLabel.textContent = '10%';
    } else {
      el.btnStartFull.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg> CHẤM TỰ ĐỘNG 1-CHẠM`;
      el.progressFillBar.style.width = '100%';
      el.progressPercentLabel.textContent = '100%';
    }
  }

  function incrementProgress(logText) {
    const match = logText.match(/\[(\d+)\/(\d+)\]/);
    if (match) {
      const cur = parseInt(match[1]);
      const total = parseInt(match[2]);
      const pct = Math.min(100, Math.round((cur / total) * 100));
      el.progressFillBar.style.width = `${pct}%`;
      el.progressPercentLabel.textContent = `${pct}%`;
      el.progressStatusText.innerHTML = `Đang chấm & dập bài: [${cur}/${total}] học sinh...`;
    }
  }

  function appendLog(line) {
    const div = document.createElement('div');
    div.className = 'log-entry';
    if (line.includes('[✓]') || line.includes('HOÀN TẤT') || line.includes('Đã xuất bản')) {
      div.className += ' success';
    } else if (line.includes('[!]') || line.includes('Lỗi')) {
      div.className += ' error';
    } else if (line.includes('AI hoàn tất:')) {
      div.className += ' info';
    }
    div.textContent = line;
    el.liveLog.appendChild(div);
    el.liveLog.scrollTop = el.liveLog.scrollHeight;
  }

  async function startGradingAction(action) {
    if (!AppState.currentSession || !el.selectScan.value) {
      alert('Vui lòng chọn buổi thi và file scan trước khi bấm chấm.');
      return;
    }

    const buoiRel = AppState.currentSession.buoi_dir;
    const scanFile = el.selectScan.value;

    el.liveLog.innerHTML = '';
    el.progressBox.style.display = 'flex';
    setGradingState(true);

    try {
      const res = await fetch('/api/start_grading', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          buoi: buoiRel,
          scan: scanFile,
          action: action
        })
      });

      const resData = await res.json();
      if (!res.ok) {
        alert('Lỗi khởi động: ' + (resData.error || 'Không xác định'));
        setGradingState(false);
      }
    } catch (err) {
      alert('Lỗi kết nối server: ' + err.message);
      setGradingState(false);
    }
  }

  async function openResultFolder() {
    if (!AppState.currentSession) return;
    const buoiRel = AppState.currentSession.buoi_dir;
    const scanBase = (AppState.currentScan || '').replace('.pdf', '');

    try {
      await fetch('/api/open_folder', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ buoi: buoiRel, scan: scanBase })
      });
    } catch (err) {
      console.error('Lỗi mở thư mục:', err);
    }
  }

  // ----------------- 7. SEARCH & FILTER -----------------

  el.inputSearch.addEventListener('input', (e) => {
    const q = e.target.value.toLowerCase().trim();
    if (!q) {
      renderStudentsTable(AppState.students);
      return;
    }

    const filtered = AppState.students.filter((s) => {
      const name = (s.ho_va_ten_chuan || s.ho_va_ten || '').toLowerCase();
      const made = (s.ma_de || '').toString().toLowerCase();
      const score = (s.tong_diem || '').toString();
      const comment = (s.loi_phe || '').toLowerCase();
      return name.includes(q) || made.includes(q) || score.includes(q) || comment.includes(q);
    });

    renderStudentsTable(filtered);
  });

  // ----------------- 8. ATTACH EVENT LISTENERS -----------------

  el.selectSession.addEventListener('change', onSessionChanged);
  el.selectScan.addEventListener('change', loadSessionData);
  el.btnLoadSession.addEventListener('click', loadSessionData);
  el.btnRefreshAll.addEventListener('click', () => {
    checkSystemStatus();
    loadSessions();
  });

  el.btnStartFull.addEventListener('click', () => startGradingAction('full'));
  el.btnReapplyAll.addEventListener('click', () => startGradingAction('apply'));
  el.btnOpenFolder.addEventListener('click', openResultFolder);

  el.btnCloseModal.addEventListener('click', () => {
    el.pdfModal.style.display = 'none';
    el.modalPdfFrame.src = 'about:blank';
  });
  el.btnSaveSingleStudent.addEventListener('click', submitModalUpdate);

  el.btnCloseEditModal.addEventListener('click', () => (el.editNameModal.style.display = 'none'));
  el.btnCancelEdit.addEventListener('click', () => (el.editNameModal.style.display = 'none'));
  el.btnConfirmEdit.addEventListener('click', submitNameCorrection);

  // Close modals on clicking backdrop
  window.addEventListener('click', (e) => {
    if (e.target === el.pdfModal) {
      el.pdfModal.style.display = 'none';
      el.modalPdfFrame.src = 'about:blank';
    }
    if (e.target === el.editNameModal) {
      el.editNameModal.style.display = 'none';
    }
  });

  // Helper
  function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  // Khởi động
  checkSystemStatus();
  loadSessions();
  initWebSocket();
});
