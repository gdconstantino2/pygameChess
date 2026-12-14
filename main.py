import chess
import chess.engine

CAMINHO_ENGINE = "stockfish-windows-x86-64-universal"

escolha = input("white, black ou both? ").strip().lower()
if escolha == "white":
    humano = {chess.WHITE}
elif escolha == "black":
    humano = {chess.BLACK}
else:
    humano = {chess.WHITE, chess.BLACK}   # você joga os dois lados (modo análise)

board = chess.Board()

with chess.engine.SimpleEngine.popen_uci(CAMINHO_ENGINE) as engine:
    #engine.configure({"Skill Level": 20})   # descomente para o motor jogar mais fraco (0 a 20)
    print(board)
    print()

    while not board.is_game_over():
        if board.turn in humano:
            info = engine.analyse(board, chess.engine.Limit(depth=15))
            print("Score (visto pelas brancas):", info["score"].white())
            print("Melhor lance:", board.san(info["pv"][0]))
            lance = input("Seu lance: ")
            try:
                board.push_san(lance)
            except ValueError:
                print("Lance inválido")
                continue
        else:
            result = engine.play(board, chess.engine.Limit(time=0.1))
            print("Motor jogou:", board.san(result.move))
            board.push(result.move)

        print(board)
        print()

    print("Fim de jogo:", board.result())