# Página /privacidade/ (Política de privacidade e cookies). Executado dentro de build_pages.py.
PRIV_DATA = "8 de dezembro de 2026"
_priv = f'''
<p><small>Atualizada em {PRIV_DATA}.</small></p>
<p>Esta política explica quais dados pessoais a Clínica Bambolê recebe pelo site, pelo WhatsApp e no atendimento, para que usa esses dados, com quem compartilha e como você pode exercer seus direitos, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018, LGPD).</p>

<h2>Quem é responsável pelos dados</h2>
<p>Clínica Bambolê – Centro de Desenvolvimento Humano, {ADDR_FULL}. Para qualquer assunto sobre dados pessoais, fale com a gente pelo e-mail <a href="mailto:{NAP["email"]}">{NAP["email"]}</a>.</p>

<h2>Quais dados recebemos</h2>
<ul>
<li><b>Navegação no site:</b> páginas visitadas, tipo de aparelho e navegador, cidade aproximada e a origem da visita (por exemplo, um anúncio). Esses dados vêm de cookies e só são coletados se você aceitar (veja "Cookies" abaixo).</li>
<li><b>Contato pelo WhatsApp ou telefone:</b> nome, número de telefone e o que você escrever na conversa.</li>
<li><b>Atendimento:</b> dados de identificação do paciente e do responsável, informações de saúde, desenvolvimento e escolaridade, relatórios e resultados de avaliações e terapias. Muitos dos nossos pacientes são crianças e adolescentes, e esses dados são fornecidos pelos pais ou responsáveis.</li>
</ul>
<p>O site não tem formulário. Pedimos que, no primeiro contato pelo WhatsApp, você informe apenas quem será atendido e qual serviço procura. Os detalhes de saúde ficam para a conversa com a equipe.</p>

<h2>Para que usamos os dados</h2>
<ul>
<li>Responder seu contato, organizar a agenda e confirmar horários.</li>
<li>Realizar avaliações, terapias e o acompanhamento do paciente, e manter o prontuário, como exigem as normas dos conselhos profissionais.</li>
<li>Emitir documentos, como recibos, relatórios e laudos.</li>
<li>Com seu consentimento, medir as visitas ao site e a eficácia dos nossos anúncios.</li>
</ul>
<p>Os dados de saúde são tratados por profissionais de saúde, para a proteção da saúde do paciente (art. 11 da LGPD), e os dados de crianças e adolescentes, sempre no melhor interesse deles (art. 14 da LGPD). Não vendemos dados pessoais.</p>

<h2>Com quem compartilhamos</h2>
<ul>
<li><b>Equipe da clínica:</b> os profissionais envolvidos no atendimento do paciente, que têm dever de sigilo profissional.</li>
<li><b>Escola, médicos e outros profissionais:</b> somente com a autorização do paciente ou do responsável.</li>
<li><b>Fornecedores de tecnologia:</b> serviços que usamos para funcionar, como WhatsApp, e-mail, sistemas de agenda e prontuário e a hospedagem do site. Com seu consentimento, também Google (Analytics e Ads) e Meta (Facebook e Instagram), para medir visitas e anúncios. Alguns desses fornecedores guardam dados fora do Brasil, com as garantias previstas na LGPD.</li>
<li><b>Autoridades:</b> quando houver obrigação legal ou ordem judicial.</li>
</ul>

<h2>Por quanto tempo guardamos</h2>
<p>O prontuário e os documentos do atendimento são guardados pelos prazos exigidos pela lei e pelas normas dos conselhos profissionais. As conversas pelo WhatsApp são guardadas por até 1 (um) ano e depois apagadas, salvo o que precisar ser registrado no prontuário. Os dados de navegação seguem os prazos das ferramentas de medição.</p>

<h2>Como protegemos</h2>
<p>O acesso aos dados é restrito a quem precisa deles para o atendimento, e usamos serviços com controle de acesso por senha. Nenhum sistema é totalmente imune a falhas. Se ocorrer um incidente que possa trazer risco aos titulares, vamos comunicar os afetados e a Autoridade Nacional de Proteção de Dados (ANPD), como determina a lei.</p>

<h2>Seus direitos</h2>
<p>Você, ou o responsável legal pelo paciente, pode pedir a qualquer momento:</p>
<ul>
<li>a confirmação de que tratamos seus dados e o acesso a eles;</li>
<li>a correção de dados incompletos ou desatualizados;</li>
<li>a exclusão de dados desnecessários ou tratados com base no consentimento, respeitados os prazos legais de guarda do prontuário;</li>
<li>informações sobre com quem compartilhamos seus dados;</li>
<li>a revogação do consentimento, inclusive dos cookies.</li>
</ul>
<p>Para isso, escreva para <a href="mailto:{NAP["email"]}">{NAP["email"]}</a>. Você também pode apresentar reclamação à ANPD.</p>

<h2 id="cookies">Cookies</h2>
<p>Cookies são pequenos arquivos que o site guarda no seu navegador. Usamos:</p>
<ul>
<li><b>Necessários:</b> guardam a sua escolha sobre cookies. Não identificam você.</li>
<li><b>Medição e anúncios (opcionais):</b> Google Analytics, Google Ads, Google Tag Manager e pixel da Meta. Só funcionam se você clicar em "Aceitar".</li>
</ul>
<div class="cookie-escolha"><p><b>Sua escolha:</b> <span data-cookies-estado>ainda não definida</span></p><div><button type="button" class="btn btn-navy" data-cookies="sim">Aceitar cookies</button><button type="button" class="btn btn-ghost" data-cookies="nao">Recusar cookies</button></div></div>
<p>Você pode mudar sua escolha aqui quando quiser. Também é possível apagar os cookies nas configurações do navegador.</p>

<h2>Mudanças nesta política</h2>
<p>Podemos atualizar esta política quando mudarmos a forma de atendimento ou de uso de dados. A data no topo indica a última atualização.</p>
'''
pages["/privacidade/"] = page("/privacidade/", "Política de privacidade e cookies | Clínica Bambolê",
    "Como a Clínica Bambolê trata dados pessoais recebidos pelo site, WhatsApp e atendimento, conforme a LGPD, e como usamos cookies.",
    head_block("Privacidade", "Política de privacidade e cookies", "Como cuidamos dos dados de pacientes, famílias e visitantes do site.", "azul") +
    f'<section class="sec"><div class="prose post-body wrap wrap-narrow">{_priv}</div></section>',
    [{"@type": "WebPage", "url": BASE + "/privacidade/", "name": "Política de privacidade e cookies"}],
    crumbs=[("Início", "/"), ("Política de privacidade", "/privacidade/")])
