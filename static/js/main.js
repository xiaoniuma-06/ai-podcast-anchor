// AI有声电台主播 - 前端逻辑

const form = document.getElementById('podcastForm');
const submitBtn = document.getElementById('submitBtn');
const loading = document.getElementById('loading');
const error = document.getElementById('error');
const result = document.getElementById('result');
const audioSource = document.getElementById('audioSource');
const audioPlayer = document.getElementById('audioPlayer');
const podcastText = document.getElementById('podcastText');
const downloadBtn = document.getElementById('downloadBtn');

// 表单提交
form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const topic = document.getElementById('topic').value.trim();
    const style = document.getElementById('style').value;

    if (!topic) {
        showError('请输入播报话题');
        return;
    }

    await generatePodcast(topic, style);
});

/**
 * 生成播报
 */
async function generatePodcast(topic, style) {
    try {
        // 隐藏结果和错误
        result.classList.add('hidden');
        error.classList.add('hidden');

        // 显示加载状态
        loading.classList.remove('hidden');
        submitBtn.disabled = true;

        // 调用API
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                topic: topic,
                style: style,
            }),
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || '生成失败');
        }

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || '生成失败');
        }

        // 显示结果
        displayResult(data);
    } catch (err) {
        console.error('生成失败:', err);
        showError(err.message || '生成失败，请重试');
    } finally {
        loading.classList.add('hidden');
        submitBtn.disabled = false;
    }
}

/**
 * 显示结果
 */
function displayResult(data) {
    // 显示文本
    podcastText.textContent = data.text;

    // 显示音频
    audioSource.src = data.audio_url;
    audioPlayer.load();

    // 设置下载链接
    const filename = data.audio_url.split('/').pop();
    downloadBtn.href = data.audio_url;
    downloadBtn.download = filename;

    // 显示结果区域
    result.classList.remove('hidden');

    // 自动播放
    setTimeout(() => {
        audioPlayer.play().catch(() => {
            console.log('自动播放被阻止，用户可手动点击播放');
        });
    }, 500);
}

/**
 * 显示错误
 */
function showError(message) {
    error.textContent = message;
    error.classList.remove('hidden');
}

// 页面加载完成
document.addEventListener('DOMContentLoaded', () => {
    console.log('AI有声电台主播 已就绪');

    // 初始化：检查API健康状态
    fetch('/api/health')
        .then((res) => res.json())
        .then((data) => {
            console.log('✓ API 服务正常');
        })
        .catch((err) => {
            console.error('✗ API 服务异常:', err);
        });
});
